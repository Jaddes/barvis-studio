# BARVIS Studio — responsive audit i mobilni redizajn (2026-12-02)

Grana: `studio-rework`. Ništa iz ovog dokumenta nije objavljeno (`main` se objavljuje automatski).
Dokazi: `refs/barvis-studio-rework/audit-2026-12-02/before/` i `/after/` (u `.gitignore`).
Snimci su pravljeni headless Edge-om preko CDP-a: stvaran skrol točkićem kroz celu stranicu, pa full-page snimak, uz merenje konzole, vodoravnog prelivanja, aktivnih animacija i nevidljivog sadržaja.

Polazno stanje = objavljeni `main` (bf5078a). Necommitovana mobilna zakrpa iz prethodnog pokušaja (carousel za priču, drugi „mobile-stage“ DOM ispod heroja, `!important` override-i, fade-up na svakom bloku) je sklonjena u `git stash` („WIP mobile patch before redesign 2026-12-02“) i **nije** osnova redizajna: uvodila je upravo dva paralelna sistema i animacije-ukras.

## 1. Merenja pre

| Širina | Visina početne | Napomena |
|---|---|---|
| 320 | 14.960 px | ≈ 26 ekrana; hero scena 290 px široka |
| 390 | 14.435 px | ≈ 17 ekrana |
| 768 | 13.426 px | tablet = telefon sa većim slovima |
| 1440 | 11.653 px | |

Konzola: bez grešaka i upozorenja. Vodoravni overflow: nema (jedino honeypot polje, namerno van ekrana). Beskonačnih animacija: nema.

## 2. Problemi koje je korisnik naveo — potvrđeni i uzrok u kodu

| # | Problem | Uzrok (vlasnik u kodu) | Prioritet |
|---|---|---|---|
| 1 | Telefon = sabijen desktop | Jedan grid koji se samo sužava; nema mobilne skale razmaka ni tipografije (`tokens.css`, `site.css`) | P0 |
| 2 | Hero scena sužena, elementi preklopljeni | `.stage` sa apsolutnim % pozicijama radi i na 320 px; ekran 1440 px prikazan u ~290 px (`site.css` §hero) | P0 |
| 3 | Linije isprekidane / kroz elemente | Hero: linije crta JS iz `getBoundingClientRect` i vodi ih **u unutrašnjost screenshot-a**, preko kartica; ne crta se ponovo posle učitavanja fonta. Proces: `vector-effect: non-scaling-stroke` + `pathLength` + `stroke-dasharray` daje **pravu isprekidanu liniju** na desktopu (dash se računa u pikselima, ne u dužini putanje) (`build.py` `sec_process`, `site.js`) | P0 |
| 4 | Priča „haos → sistem“ na telefonu | Ispod 1100 px JS uključuje `.no-anim`, pa se desktop sticky scena „razlaže“ u statičnu gomilu (sveska, chat, tabela, zapisi, screenshot jedno ispod drugog, bez teksta između) + prazna visina | P0 |
| 5 | Sticky CTA prekriva sadržaj | `.thumb-bar` (fiksna traka) stoji preko scene, kartica i statusa; na tabletu 700–899 takođe | P0 |
| 6 | Usluge zbijene | Desktop red `1fr auto` sa cenom i strelicom zalepljenim desno | P1 |
| 7 | Radovi: mali screenshotovi, prazan crni okvir | `.screen` ima crnu pozadinu bez forme dok lazy slika ne stigne | P1 |
| 8 | Tri načina = obična lista | Desktop redovi bez trajanja (sakriveno na < 700) i bez jasne akcije | P1 |
| 9 | Procena slabih granica | Isti ritam kao prethodna sekcija, opcije 88 px kartice sa sitnim opisom | P1 |
| 10 | Proces | Na telefonu nema linije uopšte; desktop linija isprekidana (vidi #3) | P1 |
| 11 | Cene | Četiri ista bloka, „od“ odlepljen od iznosa | P2 |
| 12 | O studiju | Labela „O studiju“ zalepljena odmah ispod fotografije (`row-gap: 0`), činjenice kao desktop tabela 2 kolone | P2 |
| 13 | FAQ | Ikona se sužava pri dugom pitanju (nema `flex: none` na kontejneru), open stanje samo rotacija | P2 |
| 14 | Završni CTA i forma | Alternativni kontakti između naslova i forme; „Šta vam treba“ su sitni čipovi; sticky traka može pokriti dugme | P1 |

## 3. Problemi pronađeni mimo spiska

1. **Bez JavaScripta priča gubi kraj**: `.records` i `.story-result` imaju `opacity: 0` u osnovnom CSS-u, a `.no-anim` dodaje tek JS → bez JS-a stvarni proizvod (zapisi i Fizio Alfa ekran) nikad se ne vidi. Isto pod blokiranim GSAP-om pre nego što se skripta izvrši. (P0)
2. **Isprekidana linija procesa na desktopu** je bug, ne stil (vidi #3). (P0)
3. **Sticky traka bez JS-a** ostaje vidljiva preko heroja na nekim prikazima, a na tabletu 700–899 px uvek postoji iznad sadržaja. (P0)
4. **Hero naslov se može iseći**: redovi imaju `overflow: hidden` i posle animacije; Cormorant italic prepust („meri.“, kvačica u „vašoj“) živi na ivici maske. (P1)
5. **LCP na telefonu**: preload je za desktop kalendar (`imagesizes … 86vw`) iako na telefonu taj ekran nije čitljiv; telefon dobija 50 KB slike koja ne nosi poruku. (P1)
6. **Dupliran sadržaj**: „Procena za minut“ link u heroju + put „Procena“ u tri načina + sekcija procene — tri ulaza u istu stvar u prvih 60% stranice. Cena se prikazuje u uslugama i ponovo u cenovnim orijentirima (isti iznosi). (P2 — prvo rešeno uklanjanjem linka iz mobilnog heroja; spajanje usluga i cena traži odobrenje sadržaja, vidi §9)
7. **Tablet (700–1099)** nema sopstvenu kompoziciju: hero scena puna širina sa istim preklapanjima, priča u `.no-anim` gomili, cene u jednoj koloni. (P1)
8. **Zalepljene labele**: „O studiju“ ispod slike, „Fizio Alfa · projekat za klijenta“ odmah ispod screenshot-a bez razmaka na telefonu. (P2)
9. **Prazne površine od praznog sticky prostora**: posle priče (~250 px) i između procena/proces na telefonu. (P1)
10. **Dva sistema animacija na istom elementu** u WIP zakrpi (CSS tranzicija + GSAP na `.story-mobile-panel`) — uklonjeno zajedno sa zakrpom. (info)

## 4. Conversion mapa (posle)

- **Jedan primarni CTA**: „Pokrenite projekat“ — hero, zaglavlje (≥ 560 px), mobilni meni, završna forma.
- **Kontekstualni sekundarni**: „Pogledajte radove“ (hero), „Studija slučaja“ / „Treba mi sličan sistem“ (posle Fizio Alfe), tri ulaza (upit / procena / razgovor), „Ceo cenovnik“.
- Uklonjeno na telefonu: lebdeća traka (sticky CTA) i treći ulaz u procenu u heroju. Na telefonu primarni CTA je uvek ili u heroju, ili u meniju (zaglavlje je stalno vidljivo), ili u sekciji koja je na ekranu — bez sloja preko sadržaja.

## 5. Art direction — odluke

**Vizuelna teza (ostaje):** mali studio koji rasute informacije pretvara u jedan sistem. Topli papirni haos → taman, precizan sistem obeležen limetom.

**Mobilni hero:** tekst prvo (ko · naslov · lead · dva dugmeta · uslovi). Zatim zaseban „dokaz“ blok na `--ink-1` traci: tri izvora u jednom redu (sveska, poruka, tabela) → **jedna statična SVG putanja koja se spaja u jednu liniju** → stvarni mobilni ekran Fizio Alfe (dnevna agenda: „Maja Ristić 08:00“ — ista Maja kao u svesci). Mobilni ekran zamenjuje desktop kalendar na telefonu, jer je čitljiv i „domaći“ za telefon. Prvi kadar je kompletan bez JS-a.

**Desktop/tablet hero:** izvori u levoj koloni, ekran desno, telefon namerno preko donjeg desnog ugla ekrana. Linije su **statičan SVG u koordinatama scene** (scena ima fiksan odnos stranica, izvori su centrirani na poznatim tačkama) i sve tri se spajaju u jednu tačku na levoj ivici ekrana — ne prolaze kroz screenshot ni kroz kartice, ne zavise od fonta, slike ni JS merenja, ne pomeraju se na resize/rotaciju.

**Priča (jedan DOM, dva rasporeda):** tri koraka i tri faze vizuala su u jednom kontejneru. Podrazumevani raspored (telefon, tablet, desktop bez JS-a / reduced-motion) je **korak → njegov vizual**, tri poglavlja. Samo desktop ≥ 1100 px sa animacijom dobija klasu `is-pinned`: vizuali se slažu u jednu sticky scenu i GSAP ih pretapa. Nikad nisu aktivna oba rasporeda.

**Tipografija (telefon):** display `clamp(3.25rem, 15vw, 4.5rem)`, h2 `clamp(2.25rem, 10.5vw, 3rem)`, h3 1.5–1.75rem, lead 17/1.55, tekst 16/1.6, pomoćni tekst min. 13 px, labele 11.5 px uppercase. Cormorant italic samo za jednu frazu po naslovu (bez promene). CJK bez italika (bez promene).

**Boje:** bez novih boja. Limeta = primarni CTA, aktivno, „sistem“. Rust samo greška/dug, sky samo informacija (npr. oznaka „Sopstveni proizvod“). Ritam sekcija pravi smena `--ink-0` / `--ink-1` traka (dokaz u heroju, procena, proces), ne kartice.

**Ritam sekcija (telefon):** sekcija 80 px vertikalno, zaglavlje sekcije 40 px do sadržaja, liste sa linijama 1px (usluge, cene, FAQ), samo tri ulaza i procena kao velike dodirne površine — stranica nije niz identičnih kartica.

**Mediji:** stabilni `aspect-ratio` okviri sa vidljivom „praznom“ površinom (mreža + naslov prozora) dok slika ne stigne, fallback tekst ako ne uspe. Na telefonu namerni kropovi (`object-position`) umesto umanjenog celog ekrana. Preload: desktop kalendar samo `min-width: 700px`, mobilni ekran samo `max-width: 699px`.

**Motion:** GSAP + ScrollTrigger (postojeći, vendorovani). Četiri momenta: (1) hero — redovi naslova iz maske + izvori i linije; (2) priča — pin/pretapanje samo na desktopu; (3) studija — zavesa na videu (podstranica); (4) proces — linija se iscrtava skrolom (horizontalno na desktopu, vertikalno na telefonu). Ništa drugo se ne animira. Sav sadržaj je vidljiv u osnovnom CSS-u; početna stanja postoje samo pod `html.anim`.

**Smooth scroll:** ne (prirodan skrol; Lenis/Locomotive se ne uvode). **Three.js:** ne.

## 6. Arhitektura

- `tools/site/src/home.css` — novi fajl, učitava se **poslednji** (posle `tokens`, `site`, `sections`). Sve je pod `[data-page="home"]`, organizovano po opsezima: telefon `< 700`, tablet `700–1099`, desktop `≥ 1100`. Opsezi se ne preklapaju (`max-width: 699.98px` / `min-width: 700px`).
- Zajedničke komponente koje se koriste i na podstranicama (linija procesa, FAQ ikona, okvir medija, uklonjena sticky traka) ispravljene su na mestu u `site.css`/`sections.css`.
- `build.py`: jedan DOM po sekciji; hero scena dobija statične SVG linije; priča je preuređena u koraci + faze; O studiju i završni CTA razdvojeni na delove koje grid raspoređuje po opsegu.
- `site.js`: uklonjeno crtanje linija iz JS-a, sticky traka i `no-anim-story`; priča se pinuje kroz `gsap.matchMedia` sa čišćenjem pri promeni opsega; ScrollTrigger `refresh` posle `document.fonts.ready` i učitavanja slika; `pagehide` gasi sve.
- Bez novih tekstova → svih 11 jezika dobija isti markup bez dopune prevoda.

## 7. Posle — rezultati

| Širina | Visina pre | Visina posle | Napomena |
|---|---|---|---|
| 320 | 14.960 | 15.068 | +0,7 % |
| 390 | 14.435 | 14.890 | +3 % — hero sada ima pravi dokaz (≈ +200 px), radovi veće medije (≈ +270 px); prazne površine uklonjene |
| 768 | 13.426 | 12.841 | −4 % |
| 1280 | 11.195 | 11.251 | |
| 1440 | 11.653 | 11.712 | |

Mobilna stranica nije kraća, ali više nema praznog prostora: dužina sada nosi sadržaj (vidi §9 za predlog skraćivanja spajanjem cena).

Promenjeni fajlovi: `tools/site/build.py` (hero, priča, radovi, proces, cene, O studiju, završni CTA, preload, uklonjena traka), `tools/site/src/home.css` (novo), `tools/site/src/site.css`, `tools/site/src/sections.css`, `tools/site/src/site.js`, i generisani `dist/`.

## 8. Validacija (2026-12-02, headless Edge, stvaran skrol)

- **10 rezolucija** (320×568 … 1920×1080) + 390 i 1440 pod reduced-motion i bez JS-a: 0 grešaka/upozorenja u konzoli, 0 vodoravnog prelivanja, 0 nevidljivog sadržaja (`opacity`/`visibility`), 0 aktivnih (offscreen) animacija posle skrola.
- **Bez JS-a**: hero, sve tri faze priče, radovi i forma su vidljivi; desktop priča je u dve kolone (korak uz vizual).
- **Granice**: 699/700 (mobilni dokaz ↔ scena sa linijama) i 1099/1100 (priča statična ↔ pinovana; meni ↔ navigacija) — u svakom trenutku aktivan je tačno jedan raspored.
- **Rotacija** 390×844 → 844×390 → 390×844 → 1280×800 → 390×844: pin se gasi ispod 1100 px, GSAP inline transformacije očišćene, bez prelivanja.
- **11 jezika** na 320/390/1280: bez prelivanja; naslovi redova sa dugim rečima (de, es, it, hu) više ne guraju strelicu; japanski naslov heroja manji i prelom po frazama.
- **Forma (početna)**: prazno slanje → 4 greške + fokus na „Ime“ + `aria-live` „Proverite 4 polja“; neispravan kontakt → fokus na kontakt; `?demo=ok` → uspeh sa fokusom na rezultat; `?demo=fail` i `?demo=offline` → greška, unos sačuvan; nacrt preživljava osvežavanje (sessionStorage).
- **Meni**: fokus ulazi u dijalog, Tab se vrti unutar menija, Escape vraća fokus na dugme, skrol `<html>` se zaključava i otključava. **Anchor**: fokus na sekciju, naslov 126 px od vrha (zaglavlje 64 px).
- **Mediji/performanse (lab, bez throttlinga)**: telefon preuzima samo mobilni ekran heroja (38 KB) umesto desktop kalendara; LCP 0,7 s (tekst) / 0,8 s desktop (kalendar); CLS 0.
- **Podstranice** (Kako radim, cenovnik, procena, Pokrenite projekat, obe studije, SR landing): bez grešaka i prelivanja; linija procesa ispravljena i na „Kako radim“.

Nije provereno (zahteva fizički uređaj ili pravog korisnika): stvarni Instagram/Safari iOS in-app pregledač i njihova dinamička traka, otvaranje sistemske tastature, VoiceOver/NVDA, terenski Core Web Vitals.

## 9. Otvoreno za vlasnika

- Cene se pojavljuju dva puta na početnoj (usluge „od“ + cenovni orijentiri). Predlog: u cenovnim orijentirima prikazati raspon paketa (npr. „Sajtovi 400 € – 5.000 €“) ili spojiti sekcije. Nije menjano bez odobrenja.

## 10. Drugi krug (2026-12-02, posle vizuelnog audita vlasnika)

- **Zelena linija procesa**: bila je `scrub` od `top 78%` do `bottom 62%`, pa je u sekciji koja se smiri u ekranu (npr. 1792×761) `--p` ostajao ≈ 0,81 i linija je stajala posle koraka 04. Sada se iscrtava jednom pri ulasku liste (`start: top 85%`, `end: max`, `once`), za 1,1 s, uvek do `--p: 1`; nije vezana za dalji skrol. Ako je stranica već ispod početka (reload, anchor), okida se odmah. Bez JS-a i pod reduced-motion CSS podrazumevano ima `--p: 1`.
- **Usluge + cene spojene**: sekcija „Cenovni orijentiri“ uklonjena sa početne; napomena o polaznim cenama stoji uz „Ceo cenovnik“ u uslugama. Cenovnik je netaknut.
- **Procena**: zasebna sekcija „Procena za minut“ uklonjena sa početne (ulaz ostaje kartica „Procena projekta“ u tri načina). Stranica /procena/ je netaknuta.
- **Desktop priča**: kraj pretapanja vezan za ulazak koraka 3 (`top 60%`), a visina koraka 3 za visinu sticky scene, pa se treće stanje završi ~15vh pre otpuštanja scene; donji razmak sekcije smanjen.
- **Anchor pri učitavanju** (`/#proces` i sl.): posle fontova/pina se cilj ponovo poravna ako korisnik nije sam skrolovao (pre toga je pozicija povremeno ostajala na vrhu).
- Visina početne na 390 px: **14.890 → 13.164 px** (320 px: 15.068 → 13.286; de 390: 13.797; hu 320: 13.972). Desktop 1440: 11.712 → 10.153.
- Dokazi: `refs/barvis-studio-rework/audit-2026-12-02/round2/` i `after/process-*.jpg`.

## 11. Ispravke posle code review-a (2026-12-02)

- **BFCache**: `pagehide` više ne gasi GSAP/ScrollTrigger kada `event.persisted === true`; pri povratku iz keša `ScrollTrigger.refresh()`. Pre ispravke je posle Back/Forward ostajalo 0 okidača (linija procesa trajno 0, pin priče izgubljen).
- **Anchor**: ponovno poravnanje cilja samo kad je `navigation.type === 'navigate'`; reload i obnova istorije zadržavaju poziciju korisnika.
- **Opseg home.css**: landing stranice i 404 su interno `page='home'` (zbog putanja), pa su nosile `data-page="home"`; sada `landing` / `not-found`. Šest pravila za telefon i japansko `word-break` pravilo ograničeni na `[data-page="home"]`. Provera u pregledaču: 0 pravila iz home.css se primenjuje na 13 podstranica × 3 širine.
- **Opsezi bez rupe**: telefon `not all and (min-width: 700px)`, tablet `(min-width: 700px)` + `not all and (min-width: 1100px)`, desktop `(min-width: 1100px)` — isti uslovi u CSS-u, `<source media>`, preload linkovima i `gsap.matchMedia`. Range sintaksa (`width < 700px`) namerno nije korišćena: Safari < 16.4 je ne razume i ignorisao bi ceo mobilni raspored.
