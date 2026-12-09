"""Testovi za privatni BARVIS CRM Lite panel."""
import os
import sqlite3
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request

import crm_app


class CrmTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "leads.sqlite3")
        self.cfg = crm_app.Config({"DB_PATH": self.db, "CRM_PORT": "0", "CRM_ALLOWED_USER": "owner@example.com", "CRM_CSRF_SECRET": "test-secret"})
        self.server, self.store = crm_app.make_server(self.cfg)
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        with self.store.conn() as db:
            db.execute("""INSERT INTO leads(created_at,updated_at,last_contact_at,name,contact,email,service,service_label,message,page,lang,source,status,notify_attempts)
                        VALUES('2026-12-09T10:00:00+00:00','2026-12-09T10:00:00+00:00','2026-12-09T10:00:00+00:00','Ana','ana@example.com','ana@example.com','app','Poslovna aplikacija','Treba nam novi sistem.','/','sr','google.com','new',0)""")
            self.lead_id = db.execute("SELECT id FROM leads").fetchone()[0]

    def tearDown(self):
        self.server.shutdown(); self.server.server_close(); self.tmp.cleanup()

    def req(self, path="/", method="GET", data=None, auth=True):
        headers = {"Tailscale-User-Login": "owner@example.com"} if auth else {}
        body = urllib.parse.urlencode(data).encode() if data else None
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}", data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req) as response:
                return response.status, response.read(), dict(response.headers)
        except urllib.error.HTTPError as error:
            return error.code, error.read(), dict(error.headers)

    def test_requires_tailscale_identity(self):
        self.assertEqual(self.req(auth=False)[0], 403)
        status, body, headers = self.req()
        self.assertEqual(status, 200)
        self.assertIn(b"Danas", body)
        self.assertEqual(headers["Cache-Control"], "no-store")

    def test_update_and_note(self):
        csrf = self.store and crm_app.Handler.csrf(type("H", (), {"cfg": self.cfg})(), "owner@example.com")
        status, _, _ = self.req("/lead/update", "POST", {"csrf": csrf, "id": self.lead_id, "status": "qualified", "next_action_at": "2026-12-12T10:30", "estimated_value_eur": "4000"})
        self.assertEqual(status, 200)  # urllib prati 303 do detalja
        status, body, _ = self.req("/lead/note", "POST", {"csrf": csrf, "id": self.lead_id, "body": "Dogovoren poziv.", "contact_made": "1"})
        self.assertEqual(status, 200)
        with self.store.conn() as db:
            lead = db.execute("SELECT status,estimated_value_eur,last_contact_at FROM leads WHERE id=?", (self.lead_id,)).fetchone()
            self.assertEqual((lead["status"], lead["estimated_value_eur"]), ("qualified", 4000))
            self.assertEqual(db.execute("SELECT body FROM lead_notes").fetchone()[0], "Dogovoren poziv.")

    def test_rejects_bad_csrf_and_status(self):
        self.assertEqual(self.req("/lead/update", "POST", {"csrf": "bad", "id": self.lead_id, "status": "won"})[0], 403)
        csrf = crm_app.Handler.csrf(type("H", (), {"cfg": self.cfg})(), "owner@example.com")
        self.assertEqual(self.req("/lead/update", "POST", {"csrf": csrf, "id": self.lead_id, "status": "hacked"})[0], 400)

    def test_retention_removes_old_non_won_but_keeps_won(self):
        with self.store.conn() as db:
            db.execute("UPDATE leads SET created_at='2020-01-01',updated_at='2020-01-01',last_contact_at='2020-01-01'")
            db.execute("""INSERT INTO leads(created_at,updated_at,last_contact_at,name,contact,service,message,status,notify_attempts)
                        VALUES('2020-01-01','2020-01-01','2020-01-01','Klijent','k@example.com','app','Postao je klijent.','won',0)""")
        self.assertEqual(self.store.purge_expired(), 1)
        with self.store.conn() as db:
            self.assertEqual(db.execute("SELECT status FROM leads").fetchone()[0], "won")

    def test_analytics_and_csv(self):
        with self.store.conn() as db:
            db.execute("INSERT INTO analytics_daily VALUES('2026-12-09','pageview','/','sr','direct',3)")
        self.assertEqual(self.req("/analytics")[0], 200)
        status, body, headers = self.req("/export.csv")
        self.assertEqual(status, 200)
        self.assertIn(b"ana@example.com", body)
        self.assertIn("text/csv", headers["Content-Type"])


if __name__ == "__main__":
    unittest.main()
