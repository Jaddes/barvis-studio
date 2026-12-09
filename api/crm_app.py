"""BARVIS CRM Lite — privatni, server-renderovani panel za postojeću bazu upita.

Panel sluša samo na localhost-u i očekuje Tailscale Serve identity header.
Nema registracije, JavaScript frameworka, posebne baze niti javne CRM rute.
"""
from __future__ import annotations

import csv
import hashlib
import hmac
import html
import io
import logging
import os
import re
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

from leads_api import Store as LeadsStore

log = logging.getLogger("barvis-crm")
STATUSES = ("new", "contacted", "qualified", "proposal", "won", "lost")
STATUS_NAMES = {
    "new": "Novo", "contacted": "Kontaktirano", "qualified": "Kvalifikovano",
    "proposal": "Ponuda", "won": "Dobijeno", "lost": "Izgubljeno",
}
CRM_SCHEMA = """
CREATE TABLE IF NOT EXISTS lead_notes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  lead_id INTEGER NOT NULL,
  created_at TEXT NOT NULL,
  author TEXT NOT NULL,
  body TEXT NOT NULL,
  FOREIGN KEY (lead_id) REFERENCES leads(id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS lead_notes_lead ON lead_notes (lead_id, created_at DESC);
CREATE TABLE IF NOT EXISTS crm_audit (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,
  actor TEXT NOT NULL,
  action TEXT NOT NULL,
  lead_id INTEGER,
  detail TEXT
);
CREATE INDEX IF NOT EXISTS crm_audit_time ON crm_audit (created_at DESC);
"""


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def esc(value) -> str:
    return html.escape(str(value or ""), quote=True)


def money(value) -> str:
    return f"{int(value):,} €".replace(",", ".") if value not in (None, "") else "—"


class Config:
    def __init__(self, env=None):
        env = env or os.environ
        self.db_path = env.get("DB_PATH", "/data/leads.sqlite3")
        self.host = env.get("CRM_HOST", "127.0.0.1")
        self.port = int(env.get("CRM_PORT", "8010"))
        self.allowed_user = env.get("CRM_ALLOWED_USER", "").strip().lower()
        self.csrf_secret = env.get("CRM_CSRF_SECRET", "").strip()
        self.dev_user = env.get("CRM_DEV_USER", "").strip().lower()
        if not self.csrf_secret:
            raise RuntimeError("CRM_CSRF_SECRET mora biti podešen")


class Store:
    def __init__(self, path: str):
        LeadsStore(path)  # kreira/migrira zajedničke leads i analytics tabele
        self.path = path
        with self.conn() as db:
            db.executescript(CRM_SCHEMA)
        self.purge_expired()

    @contextmanager
    def conn(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        try:
            with db:
                yield db
        finally:
            db.close()

    def purge_expired(self) -> int:
        """Upite koji nisu postali posao briše 12 meseci posle poslednjeg kontakta."""
        cutoff = (datetime.now(timezone.utc) - timedelta(days=365)).isoformat(timespec="seconds")
        with self.conn() as db:
            ids = [r[0] for r in db.execute(
                "SELECT id FROM leads WHERE status != 'won' AND COALESCE(last_contact_at, updated_at, created_at) < ?", (cutoff,))]
            if ids:
                marks = ",".join("?" for _ in ids)
                db.execute(f"DELETE FROM lead_notes WHERE lead_id IN ({marks})", ids)
                db.execute(f"DELETE FROM leads WHERE id IN ({marks})", ids)
            return len(ids)

    def dashboard(self):
        with self.conn() as db:
            counts = {r[0]: r[1] for r in db.execute("SELECT status, COUNT(*) FROM leads GROUP BY status")}
            pipeline = db.execute("SELECT COALESCE(SUM(estimated_value_eur),0) FROM leads WHERE status IN ('qualified','proposal')").fetchone()[0]
            due = db.execute("SELECT * FROM leads WHERE next_action_at IS NOT NULL AND next_action_at != '' AND status NOT IN ('won','lost') ORDER BY next_action_at LIMIT 8").fetchall()
            recent = db.execute("SELECT * FROM leads ORDER BY created_at DESC LIMIT 8").fetchall()
            return counts, pipeline, due, recent

    def leads(self, status="", query=""):
        sql, args = "SELECT * FROM leads WHERE 1=1", []
        if status in STATUSES:
            sql += " AND status = ?"; args.append(status)
        if query:
            sql += " AND (name LIKE ? OR contact LIKE ? OR message LIKE ?)"
            args.extend([f"%{query}%"] * 3)
        sql += " ORDER BY CASE status WHEN 'new' THEN 0 WHEN 'contacted' THEN 1 WHEN 'qualified' THEN 2 WHEN 'proposal' THEN 3 ELSE 4 END, COALESCE(next_action_at, '9999'), created_at DESC LIMIT 300"
        with self.conn() as db:
            return db.execute(sql, args).fetchall()

    def lead(self, lead_id: int):
        with self.conn() as db:
            lead = db.execute("SELECT * FROM leads WHERE id = ?", (lead_id,)).fetchone()
            notes = db.execute("SELECT * FROM lead_notes WHERE lead_id = ? ORDER BY created_at DESC", (lead_id,)).fetchall()
            return lead, notes

    def update(self, lead_id: int, data: dict, actor: str) -> bool:
        status = data.get("status", "")
        if status not in STATUSES:
            return False
        next_action = data.get("next_action_at", "")[:25]
        if next_action and not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", next_action):
            return False
        raw_value = data.get("estimated_value_eur", "").strip()
        if raw_value and not raw_value.isdigit():
            return False
        value = min(int(raw_value), 100_000_000) if raw_value else None
        now = utcnow()
        with self.conn() as db:
            exists = db.execute("SELECT 1 FROM leads WHERE id = ?", (lead_id,)).fetchone()
            if not exists:
                return False
            db.execute("UPDATE leads SET status=?, next_action_at=?, estimated_value_eur=?, updated_at=? WHERE id=?",
                       (status, next_action or None, value, now, lead_id))
            db.execute("INSERT INTO crm_audit(created_at,actor,action,lead_id,detail) VALUES(?,?,?,?,?)",
                       (now, actor, "lead_update", lead_id, f"status={status}"))
        return True

    def add_note(self, lead_id: int, body: str, actor: str, contact_made: bool = False) -> bool:
        body = body.strip()[:5000]
        if not body:
            return False
        now = utcnow()
        with self.conn() as db:
            if not db.execute("SELECT 1 FROM leads WHERE id=?", (lead_id,)).fetchone():
                return False
            db.execute("INSERT INTO lead_notes(lead_id,created_at,author,body) VALUES(?,?,?,?)", (lead_id, now, actor, body))
            if contact_made:
                db.execute("UPDATE leads SET last_contact_at=?, updated_at=? WHERE id=?", (now, now, lead_id))
            else:
                db.execute("UPDATE leads SET updated_at=? WHERE id=?", (now, lead_id))
            db.execute("INSERT INTO crm_audit(created_at,actor,action,lead_id,detail) VALUES(?,?,?,?,?)",
                       (now, actor, "note_add", lead_id, "note"))
        return True

    def analytics(self, days=30):
        since = (datetime.now(timezone.utc).date() - timedelta(days=max(1, min(days, 365)) - 1)).isoformat()
        with self.conn() as db:
            events = db.execute("SELECT event,SUM(count) n FROM analytics_daily WHERE day>=? GROUP BY event ORDER BY n DESC", (since,)).fetchall()
            pages = db.execute("SELECT path,SUM(count) n FROM analytics_daily WHERE day>=? AND event='pageview' GROUP BY path ORDER BY n DESC LIMIT 25", (since,)).fetchall()
            sources = db.execute("SELECT source,SUM(count) n FROM analytics_daily WHERE day>=? AND event='pageview' GROUP BY source ORDER BY n DESC LIMIT 20", (since,)).fetchall()
            langs = db.execute("SELECT lang,SUM(count) n FROM analytics_daily WHERE day>=? AND event='pageview' GROUP BY lang ORDER BY n DESC", (since,)).fetchall()
            return events, pages, sources, langs

    def export_csv(self) -> str:
        with self.conn() as db:
            rows = db.execute("SELECT id,created_at,updated_at,last_contact_at,name,contact,service,service_label,status,next_action_at,estimated_value_eur,source,page,lang,message FROM leads ORDER BY id").fetchall()
        out = io.StringIO(newline="")
        writer = csv.writer(out)
        writer.writerow(rows[0].keys() if rows else ["id","created_at","name","contact","status"])
        writer.writerows([tuple(r) for r in rows])
        return out.getvalue()


STYLE = """
:root{--ink:#10120f;--paper:#f4f1e8;--lime:#d9ff43;--muted:#676b62;--line:#d7d5ca;--white:#fff;--red:#9d2929}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}a{color:inherit}.shell{max-width:1180px;margin:auto;padding:22px}.top{display:flex;align-items:center;gap:18px;justify-content:space-between;margin-bottom:28px}.brand{font-weight:900;letter-spacing:-.04em;font-size:24px}.brand i{color:#87a500;font-style:normal}.nav{display:flex;gap:8px;flex-wrap:wrap}.nav a,.btn{border:1px solid var(--ink);border-radius:999px;padding:9px 14px;text-decoration:none;background:transparent;font:inherit;cursor:pointer}.nav a:hover,.btn:hover,.btn.primary{background:var(--ink);color:white}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.card,.panel{background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:16px;padding:18px}.metric b{display:block;font-size:30px;letter-spacing:-.05em}.metric span,.muted{color:var(--muted)}h1{font-size:clamp(32px,5vw,58px);line-height:1;letter-spacing:-.055em;margin:0 0 24px}h2{font-size:22px;margin:0 0 14px}.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}table{border-collapse:collapse;width:100%;background:rgba(255,255,255,.72);border-radius:14px;overflow:hidden}th,td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:12px;text-transform:uppercase;color:var(--muted)}tr:last-child td{border:0}.badge{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:3px 8px;font-size:12px}.new{background:var(--lime);border-color:#b8d830}.won{background:#d8f4dc}.lost{background:#eee}.filters,.form-row{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:15px}input,select,textarea{background:white;border:1px solid #b9b9af;border-radius:10px;padding:10px 11px;font:inherit;max-width:100%}textarea{width:100%;min-height:120px}.detail{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(280px,.75fr);gap:16px}.message{white-space:pre-wrap;background:#fff;border-radius:12px;padding:14px}.note{border-left:3px solid var(--lime);padding:7px 0 7px 12px;margin:12px 0}.note small{color:var(--muted)}.empty{padding:28px;color:var(--muted);text-align:center}.bar{display:grid;grid-template-columns:minmax(130px,1fr) 3fr 55px;gap:10px;align-items:center;margin:8px 0}.bar i{height:8px;background:var(--lime);border-radius:99px}.danger{color:var(--red)}@media(max-width:800px){.grid{grid-template-columns:1fr 1fr}.cols,.detail{grid-template-columns:1fr}.shell{padding:14px}table{display:block;overflow:auto}.top{align-items:flex-start;flex-direction:column}}@media(max-width:480px){.grid{grid-template-columns:1fr}.nav a{padding:7px 10px}}
"""


def layout(title: str, body: str, user: str) -> str:
    return f"""<!doctype html><html lang="sr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} · BARVIS CRM</title><style>{STYLE}</style></head><body><main class="shell"><header class="top"><a class="brand" href="/"><i>BARVIS</i> CRM Lite</a><nav class="nav"><a href="/">Danas</a><a href="/leads">Upiti</a><a href="/analytics">Analitika</a><a href="/export.csv">CSV</a></nav></header>{body}<footer class="muted" style="margin-top:28px">Privatno preko Tailscale · {esc(user)}</footer></main></body></html>"""


def lead_rows(rows) -> str:
    if not rows:
        return '<div class="empty">Nema upita u ovom prikazu.</div>'
    body = "".join(f"<tr><td><a href='/lead?id={r['id']}'><b>{esc(r['name'])}</b></a><br><span class='muted'>{esc(r['contact'])}</span></td><td>{esc(r['service_label'] or r['service'])}</td><td><span class='badge {esc(r['status'])}'>{esc(STATUS_NAMES.get(r['status'], r['status']))}</span></td><td>{esc(r['next_action_at'] or '—')}</td><td>{money(r['estimated_value_eur'])}</td></tr>" for r in rows)
    return f"<table><thead><tr><th>Kontakt</th><th>Usluga</th><th>Status</th><th>Sledeće</th><th>Vrednost</th></tr></thead><tbody>{body}</tbody></table>"


class Handler(BaseHTTPRequestHandler):
    cfg: Config
    store: Store

    def log_message(self, fmt, *args):
        log.info("crm %s", fmt % args)

    def user(self):
        user = (self.headers.get("Tailscale-User-Login") or self.cfg.dev_user).strip().lower()
        if not user or (self.cfg.allowed_user and user != self.cfg.allowed_user):
            return None
        return user

    def csrf(self, user):
        return hmac.new(self.cfg.csrf_secret.encode(), user.encode(), hashlib.sha256).hexdigest()

    def send_common_headers(self, status=200, ctype="text/html; charset=utf-8", length=None):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        if length is not None:
            self.send_header("Content-Length", str(length))
        self.end_headers()

    def send_html(self, title, body, user, status=200):
        raw = layout(title, body, user).encode()
        self.send_common_headers(status, length=len(raw)); self.wfile.write(raw)

    def redirect(self, path):
        self.send_response(303); self.send_header("Location", path); self.send_header("Cache-Control", "no-store"); self.end_headers()

    def do_GET(self):
        path = urlparse(self.path)
        if path.path == "/healthz":
            raw = b'{"ok":true}'; self.send_common_headers(200, "application/json", len(raw)); return self.wfile.write(raw)
        user = self.user()
        if not user:
            return self.send_html("Zabranjen pristup", "<h1>Pristup nije dozvoljen.</h1><p>CRM se otvara samo kroz privatni Tailscale Serve link.</p>", "", 403)
        q = parse_qs(path.query)
        if path.path == "/":
            counts, pipeline, due, recent = self.store.dashboard()
            metrics = "".join(f"<div class='card metric'><b>{counts.get(s,0)}</b><span>{STATUS_NAMES[s]}</span></div>" for s in ("new","contacted","qualified")) + f"<div class='card metric'><b>{money(pipeline)}</b><span>Aktivni pipeline</span></div>"
            body = f"<h1>Danas</h1><section class='grid'>{metrics}</section><section class='cols'><div><h2>Sledeće radnje</h2>{lead_rows(due)}</div><div><h2>Poslednji upiti</h2>{lead_rows(recent)}</div></section>"
            return self.send_html("Danas", body, user)
        if path.path == "/leads":
            status, query = q.get("status", [""])[0], q.get("q", [""])[0][:100]
            opts = '<option value="">Svi statusi</option>' + "".join(f'<option value="{s}"{" selected" if s==status else ""}>{STATUS_NAMES[s]}</option>' for s in STATUSES)
            body = f"<h1>Upiti</h1><form class='filters'><input name='q' value='{esc(query)}' placeholder='Ime, kontakt ili poruka'><select name='status'>{opts}</select><button class='btn primary'>Filtriraj</button></form>{lead_rows(self.store.leads(status, query))}"
            return self.send_html("Upiti", body, user)
        if path.path == "/lead":
            try: lead_id = int(q.get("id", ["0"])[0])
            except ValueError: lead_id = 0
            lead, notes = self.store.lead(lead_id)
            if not lead: return self.send_html("Nije pronađeno", "<h1>Upit nije pronađen.</h1>", user, 404)
            opts = "".join(f'<option value="{s}"{" selected" if s==lead["status"] else ""}>{STATUS_NAMES[s]}</option>' for s in STATUSES)
            token = self.csrf(user)
            contact = esc(lead['contact']); href = ("mailto:" if "@" in lead['contact'] else "tel:") + quote(lead['contact'], safe="@+.-")
            notes_html = "".join(f"<div class='note'><small>{esc(n['created_at'])} · {esc(n['author'])}</small><div>{esc(n['body'])}</div></div>" for n in notes) or '<p class="muted">Još nema beleški.</p>'
            body = f"""<p><a href='/leads'>← Svi upiti</a></p><h1>{esc(lead['name'])}</h1><section class='detail'><div class='panel'><h2>Upit #{lead['id']}</h2><p><a class='btn primary' href='{href}'>{contact}</a></p><p class='muted'>{esc(lead['service_label'] or lead['service'])} · {esc(lead['lang'])} · {esc(lead['source'] or 'direct')} · {esc(lead['created_at'])}</p><div class='message'>{esc(lead['message'])}</div></div><div class='panel'><h2>Prodajni korak</h2><form method='post' action='/lead/update'><input type='hidden' name='csrf' value='{token}'><input type='hidden' name='id' value='{lead['id']}'><p><label>Status<br><select name='status'>{opts}</select></label></p><p><label>Sledeća radnja<br><input type='datetime-local' name='next_action_at' value='{esc(lead['next_action_at'])}'></label></p><p><label>Okvirna vrednost (€)<br><input type='number' min='0' name='estimated_value_eur' value='{esc(lead['estimated_value_eur'])}'></label></p><button class='btn primary'>Sačuvaj</button></form></div></section><section class='panel' style='margin-top:16px'><h2>Beleške i kontakti</h2><form method='post' action='/lead/note'><input type='hidden' name='csrf' value='{token}'><input type='hidden' name='id' value='{lead['id']}'><textarea name='body' maxlength='5000' required placeholder='Šta je dogovoreno, sledeći korak, važan detalj…'></textarea><p><label><input type='checkbox' name='contact_made' value='1'> Ovo je bio kontakt sa klijentom</label></p><button class='btn primary'>Dodaj belešku</button></form>{notes_html}</section>"""
            return self.send_html(lead['name'], body, user)
        if path.path == "/analytics":
            try: days = int(q.get("days", ["30"])[0])
            except ValueError: days = 30
            events, pages, sources, langs = self.store.analytics(days)
            def bars(rows, key):
                top = max([r['n'] for r in rows] or [1])
                return "".join(f"<div class='bar'><span>{esc(r[key])}</span><i style='width:{max(2,round(r['n']/top*100))}%'></i><b>{r['n']}</b></div>" for r in rows) or '<p class="muted">Još nema podataka.</p>'
            body = f"<h1>Analitika</h1><form class='filters'><select name='days'>{''.join(f'<option value="{d}"{" selected" if d==days else ""}>{d} dana</option>' for d in (7,30,90,365))}</select><button class='btn'>Prikaži</button></form><section class='grid'>{''.join(f'<div class="card metric"><b>{r["n"]}</b><span>{esc(r["event"])}</span></div>' for r in events)}</section><section class='cols'><div class='panel'><h2>Stranice</h2>{bars(pages,'path')}</div><div><div class='panel'><h2>Izvori</h2>{bars(sources,'source')}</div><div class='panel' style='margin-top:16px'><h2>Jezici</h2>{bars(langs,'lang')}</div></div></section>"
            return self.send_html("Analitika", body, user)
        if path.path == "/export.csv":
            raw = self.store.export_csv().encode("utf-8-sig")
            self.send_response(200); self.send_header("Content-Type", "text/csv; charset=utf-8"); self.send_header("Content-Disposition", "attachment; filename=barvis-leads.csv"); self.send_header("Cache-Control", "no-store"); self.send_header("Content-Length", str(len(raw))); self.end_headers(); return self.wfile.write(raw)
        return self.send_html("Nije pronađeno", "<h1>Stranica nije pronađena.</h1>", user, 404)

    def do_POST(self):
        user = self.user()
        if not user:
            return self.send_html("Zabranjen pristup", "<h1>Pristup nije dozvoljen.</h1>", "", 403)
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length > 20_000:
            return self.send_html("Prevelik zahtev", "<h1>Zahtev je prevelik.</h1>", user, 413)
        data = {k: v[0] for k, v in parse_qs(self.rfile.read(length).decode("utf-8", "replace")).items()}
        if not hmac.compare_digest(data.get("csrf", ""), self.csrf(user)):
            return self.send_html("Nevažeći zahtev", "<h1>Nevažeći sigurnosni token.</h1>", user, 403)
        try: lead_id = int(data.get("id", "0"))
        except ValueError: lead_id = 0
        path = urlparse(self.path).path
        if path == "/lead/update" and self.store.update(lead_id, data, user):
            return self.redirect(f"/lead?id={lead_id}")
        if path == "/lead/note" and self.store.add_note(lead_id, data.get("body", ""), user, data.get("contact_made") == "1"):
            return self.redirect(f"/lead?id={lead_id}")
        return self.send_html("Nevažeći zahtev", "<h1>Podaci nisu sačuvani.</h1>", user, 400)


def make_server(cfg: Config):
    store = Store(cfg.db_path)
    handler = type("CrmHandler", (Handler,), {"cfg": cfg, "store": store})
    server = ThreadingHTTPServer((cfg.host, cfg.port), handler)
    server.daemon_threads = True
    return server, store


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = Config()
    server, store = make_server(cfg)
    stop = threading.Event()
    def maintenance():
        while not stop.wait(24 * 60 * 60):
            log.info("dnevno održavanje: obrisano zastarelih upita: %s", store.purge_expired())
    threading.Thread(target=maintenance, name="crm-maintenance", daemon=True).start()
    log.info("BARVIS CRM Lite sluša na 127.0.0.1:%s; obrisano zastarelih upita: %s", server.server_address[1], store.purge_expired())
    server.serve_forever()


if __name__ == "__main__":
    main()
