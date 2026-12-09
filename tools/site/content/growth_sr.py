"""SR stranice visokog intenziteta, vodiči i autorski profil.

Tekstovi su zasnovani na javno opisanim uslugama i stvarnom načinu rada BARVIS Studija.
Ne unositi statistike, izjave klijenata ili rezultate bez proverljivog izvora i dozvole.
"""

UPDATED_ISO = '2026-12-07'
UPDATED_HUMAN = '7. decembar 2026.'

UI = dict(
    related='Povezano', written_by='Piše', updated='Ažurirano', faq='Česta pitanja',
    start_project='Pokrenite projekat', editorial_cta='Razgovor počinje od vašeg procesa.',
    editorial_cta_text='Pošaljite par rečenica o tome kako radite danas i gde nastaje najviše ručnog posla.',
    send_inquiry='Pošaljite upit', estimate='Napravite procenu', read_guide='Pročitajte vodič',
    services='Usluge', services_heading='Od čitanja do konkretnog rešenja.', guides_written='Vodiči koje pišem',
    verified='Proverljive informacije', ai_h1='BARVIS Studio — <span class="ed">usluge, lokacija i radovi.</span>',
    ai_intro='Ova stranica je kratak, javni izvor činjenica o studiju.', basic_data='Osnovni podaci',
    name='Naziv', founder_contact='Osnivač i osoba za kontakt', location='Lokacija', service_area='Područje rada',
    contact='Kontakt', what_we_do='Čime se BARVIS Studio bavi',
    what_we_do_text='Studio projektuje i razvija digitalne sisteme za konkretan način rada firme. Usluga se može opisati kao razvoj softvera po meri, izrada web aplikacija, aplikacija za zakazivanje, izrada poslovnih sajtova ili automatizacija procesa.',
    related_terms='Srodni izrazi', published_work='Objavljeni radovi', author_guides='Autor i stručni vodiči',
    author_guides_text='Sadržaj potpisuje Boris Lahos, osnivač i developer BARVIS Studija. Praktični tekstovi o obimu, cenama, podacima i održavanju nalaze se u centru znanja.',
    important_notes='Važne napomene',
    ai_note='BARVIS Studio je studio iz Novog Sada i radi online sa klijentima širom Srbije. Nije fizička prodavnica niti poslovnica otvorena za dolazak bez dogovora. Cene na sajtu su polazne; konačan obim, cena i rok navode se u pisanoj ponudi.',
    machine_version='Mašinski čitljiva verzija', key_pages='Mapa ključnih stranica', knowledge_center='centru znanja',
)


COMMERCIAL = {
    'custom-software': dict(
        slug='poslovni-softver-po-meri/',
        title='Poslovni softver po meri za firme u Srbiji | BARVIS Studio',
        desc='Razvoj poslovnog softvera i internih web aplikacija po meri: klijenti, termini, naplata, evidencija i izveštaji. Novi Sad, cela Srbija.',
        label='Poslovni softver po meri · Novi Sad',
        h1='Sistem napravljen oko <span class="ed">vašeg načina rada.</span>',
        lead='Kada gotov program traži previše zaobilaznih koraka, pravim poslovnu aplikaciju koja prati kako vaš tim zaista radi — od klijenta i termina do naplate i izveštaja.',
        service_type='Razvoj poslovnog softvera po meri',
        sections=[
            ('Kada softver po meri ima smisla', [
                'Softver po meri ima smisla kada posao već ima jasan proces, ali se podaci vode kroz više tabela, poruka i nepovezanih programa. Cilj nije da se svaki korak digitalizuje, već da se uklone prepisivanje, dupli unosi i situacije u kojima samo jedna osoba zna gde se nešto nalazi.',
                'Najčešći signali su preklapanje termina, ručno računanje dugovanja, više verzija iste Excel tabele, izveštaji koji se sklapaju satima i gotov program koji tim koristi samo delimično.'
            ], ['Jedan izvor podataka za ceo tim', 'Pravila prilagođena stvarnom procesu', 'Pristup sa računara, tableta i telefona', 'Mogućnost kasnijeg razvoja bez menjanja celog sistema']),
            ('Šta poslovna aplikacija može da obuhvati', [
                'Tipična prva verzija povezuje klijente, termine, usluge, naplatu i osnovne izveštaje. Kasnije se mogu dodati podsetnici, uloge zaposlenih, dokumenti, uvoz podataka, izvoz za knjigovođu ili povezivanje sa drugim servisima.',
                'Obim se određuje pre razvoja. Prvo se mapira kako posao izgleda danas, zatim se bira najmanja verzija koja rešava glavni problem i može bezbedno da raste.'
            ], ['CRM i kartoni klijenata', 'Zakazivanje i raspored zaposlenih', 'Naplata, dugovanja i cenovnici', 'Izveštaji, CSV/PDF izvoz i automatizovana obaveštenja']),
            ('Kako izgleda saradnja', [
                'Početak je razgovor o procesu, ne lista tehnologija. Nakon toga dobijate pisanu ponudu sa ekranima, funkcijama, rokom i cenom. Razvoj ide po celinama koje možete da pregledate, a pre puštanja u rad prolaze se podaci, prava pristupa, rezervne kopije i obuka.',
                'Kod, pristupi i način održavanja dogovaraju se pre početka, tako da nema zavisnosti od neizgovorenih pretpostavki.'
            ], ['Analiza procesa', 'Prototip ili jasan plan ekrana', 'Razvoj i redovne provere', 'Prenos podataka, obuka i podrška'])],
        faq=[
            ('Koliko košta poslovni softver po meri?', 'Jednostavnija poslovna aplikacija kreće od javno navedene polazne cene u cenovniku. Konačna cena zavisi od broja uloga, ekrana, pravila i povezivanja sa drugim sistemima.'),
            ('Da li mora sve da se napravi odjednom?', 'Ne. Preporuka je da prva verzija reši jedan važan tok od početka do kraja, a da se dodatne funkcije uvode tek kada osnovni sistem radi u praksi.'),
            ('Može li postojeći Excel da se prenese?', 'Može kada su kolone i podaci dovoljno dosledni. Pre uvoza se pravi proba, proveravaju duplikati i dogovara šta se prenosi, a šta ostaje u arhivi.')],
        related=['guide-cost', 'guide-ready-vs-custom', 'guide-requirements', 'guide-maintenance']),
    'web-apps': dict(
        slug='web-aplikacije-novi-sad/',
        title='Razvoj web aplikacija, Novi Sad i Srbija | BARVIS Studio',
        desc='Web aplikacije po meri za male firme i timove: siguran pristup sa računara i telefona, poslovna pravila, baze podataka i održavanje.',
        label='Razvoj web aplikacija · Novi Sad',
        h1='Aplikacija dostupna tamo gde <span class="ed">vaš tim radi.</span>',
        lead='Projektujem i razvijam web aplikacije koje rade u pregledaču, na računaru i telefonu, sa podacima, korisničkim ulogama i pravilima prilagođenim vašem poslu.',
        service_type='Razvoj web aplikacija',
        sections=[
            ('Šta je poslovna web aplikacija', [
                'Web aplikacija se otvara preko pregledača, ali za razliku od običnog sajta obrađuje podatke i omogućava prijavu korisnika. Može da vodi termine, klijente, zadatke, naplatu, dokumente ili interne procese.',
                'Prednost je što tim koristi isti sistem sa različitih uređaja, bez ručnog slanja novih verzija programa na svaki računar.'
            ], ['Korisnički nalozi i uloge', 'Centralna baza podataka', 'Prilagođen prikaz za telefon', 'Rezervne kopije i kontrola pristupa']),
            ('Tehnologija je sredstvo, ne ponuda', [
                'BARVIS Studio razvija sisteme prvenstveno u Python/Django okruženju, uz JavaScript, PostgreSQL i Docker kada odgovaraju projektu. Izbor tehnologije dolazi posle zahteva za bezbednost, pouzdanost, održavanje i očekivani rast.',
                'Klijent dobija objašnjenje gde aplikacija radi, ko ima pristup, kako se pravi rezervna kopija i šta se dešava ako se kasnije promeni server ili održavalac.'
            ], ['Django i Python za poslovna pravila', 'PostgreSQL za pouzdane podatke', 'Docker za ponovljivo postavljanje', 'Pristupačan interfejs za tastaturu i telefon']),
            ('Od ideje do prve verzije', [
                'Pre razvoja se određuje glavni korisnik i posao koji mora da završi. Prva verzija ne pokušava da zameni sve alate, već da jedan važan tok učini jasnim i pouzdanim.',
                'Rok zavisi od obima, dostupnosti podataka i brzine povratnih informacija. Manji alat se meri nedeljama, a složen poslovni sistem fazama.'
            ], ['Mapiranje korisničkog toka', 'Prototip ključnih ekrana', 'Razvoj i testiranje', 'Objava, obuka i održavanje'])],
        faq=[
            ('Da li je web aplikacija isto što i sajt?', 'Ne. Sajt uglavnom predstavlja firmu i sadržaj, dok web aplikacija ima prijavu, podatke i radne funkcije kao što su termini, kartoni, zadaci ili naplata.'),
            ('Da li radi na telefonu?', 'Da, ako je mobilni rad deo zahteva. Interfejs i važni tokovi se projektuju i proveravaju za telefon, a ne samo naknadno smanjuju.'),
            ('Gde se aplikacija hostuje?', 'Može na privatnom ili cloud serveru, u zavisnosti od podataka, budžeta i potrebe za održavanjem. Tačan model ulazi u ponudu.')],
        related=['guide-duration', 'guide-requirements', 'guide-maintenance']),
    'automation': dict(
        slug='automatizacija-poslovanja/',
        title='Automatizacija poslovanja za male firme | BARVIS Studio',
        desc='Automatizacija ponavljajućih poslovnih procesa: prenos i sređivanje podataka, podsetnici, izveštaji i povezivanje alata. Novi Sad i Srbija.',
        label='Automatizacija poslovanja',
        h1='Manje prepisivanja. <span class="ed">Manje prostora za grešku.</span>',
        lead='Ako zaposleni svakog dana kopiraju iste podatke, ručno šalju podsetnike ili sastavljaju iste izveštaje, taj tok se često može pojednostaviti bez izgradnje velikog sistema.',
        service_type='Automatizacija poslovnih procesa',
        sections=[
            ('Šta vredi automatizovati', [
                'Najbolji kandidati su poslovi koji se često ponavljaju, imaju jasna pravila i oduzimaju vreme bez donošenja nove odluke. Automatizacija ne treba da sakrije nejasan proces; prvo se proverava šta ulazi, ko potvrđuje rezultat i šta se dešava kada podaci nisu ispravni.',
                'Dobar prvi projekat je mali, merljiv i može lako da se proveri paralelno sa postojećim načinom rada.'
            ], ['Prenos podataka iz formulara ili tabela', 'Automatski podsetnici i obaveštenja', 'Periodični izveštaji', 'Uvoz, izvoz i povezivanje postojećih alata']),
            ('Primeri za male timove', [
                'Ordinacija može automatski pripremiti raspored i podsetnike. Servis može povezati prijem posla, status i obaveštenje klijentu. Mali tim može iz istih podataka dobiti nedeljni izveštaj bez ponovnog sastavljanja tabele.',
                'Svaki primer zahteva proveru privatnosti, pristupa i grešaka. Automatska poruka ili izveštaj mora imati jasan izvor podataka i osobu koja može da reaguje kada tok stane.'
            ], ['Ordinacije i termini', 'Servisi i statusi poslova', 'Prodaja i obrada upita', 'Interni izveštaji i administracija']),
            ('Kako se meri rezultat', [
                'Pre početka se zapisuje koliko puta se posao ponavlja, koliko traje i koje greške se javljaju. Posle uvođenja poredi se isto: vreme, broj ručnih koraka i broj izuzetaka koji traže intervenciju.',
                'Bez početnog merenja automatizacija može delovati korisno, ali nije moguće pouzdano reći da li je donela uštedu.'
            ], ['Vreme po jednom ponavljanju', 'Broj ručnih prenosa podataka', 'Broj grešaka ili vraćanja', 'Vreme potrebno za proveru rezultata'])],
        faq=[
            ('Da li automatizacija zahteva novu aplikaciju?', 'Ne uvek. Nekad je dovoljan mali alat ili povezivanje postojećih sistema. Nova aplikacija ima smisla kada je potrebno više korisnika, podataka i pravila.'),
            ('Može li se automatizovati Excel proces?', 'Često može, ali prvo treba proveriti kvalitet tabela, duplikate i način na koji ljudi trenutno ispravljaju izuzetke.'),
            ('Kako se sprečavaju pogrešni rezultati?', 'Validacijom ulaza, probnim radom, evidencijom izvršavanja i jasnim putem za ručnu proveru kada pravilo nije dovoljno.')],
        related=['guide-excel', 'guide-requirements', 'guide-maintenance']),
    'small-business': dict(
        slug='softver-za-male-firme/',
        title='Softver za male firme, ordinacije, salone i servise | BARVIS Studio',
        desc='Softver za male firme i uslužne timove: termini, klijenti, usluge, naplata i pregled poslovanja u jednom sistemu.',
        label='Softver za male firme',
        h1='Manji tim ne znači <span class="ed">jednostavan posao.</span>',
        lead='Ordinacije, saloni, servisi, treneri i mali timovi često imaju isti problem: posao raste, a evidencija ostaje rasuta između sveske, poruka i tabela.',
        service_type='Poslovni softver za male firme',
        sections=[
            ('Jedan sistem za svakodnevni rad', [
                'Mali tim nema vremena za složen ERP koji traži posebnog administratora. Potreban je jasan sistem za nekoliko poslova koji se rade svakog dana: pronaći klijenta, zakazati termin, zabeležiti uslugu, naplatiti i videti šta je ostalo otvoreno.',
                'Uloge i ekran treba da odgovaraju stvarnom timu. Vlasniku je važan pregled, zaposlenom sledeći zadatak ili termin, a klijentu tačna i pravovremena informacija.'
            ], ['Klijenti i istorija saradnje', 'Termini ili radni nalozi', 'Usluge, cene i naplata', 'Pregled obaveza i rezultata']),
            ('Gotov program ili rešenje po meri', [
                'Gotov program je bolji izbor kada se vaš proces uklapa u standardnu praksu i možete prihvatiti njegov način rada. Rešenje po meri ima smisla kada posebna pravila direktno utiču na kvalitet usluge, vreme tima ili naplatu.',
                'Pre odluke treba sabrati ukupni trošak: pretplatu, obuku, dodatke, prenos podataka i vreme koje tim i dalje troši na zaobilazne korake.'
            ], ['Standardan proces: prvo probati gotovo rešenje', 'Posebna pravila: razmotriti razvoj po meri', 'Nejasan proces: prvo ga mapirati', 'Rast u fazama: početi najmanjom korisnom verzijom']),
            ('Delatnosti i prilagođavanje', [
                'Isti osnovni blokovi mogu da služe različitim delatnostima, ali nazivi, pravila i prioriteti nisu isti. Termin u ordinaciji, radni nalog u servisu i čas kod trenera imaju sličnu strukturu, ali drugačije trajanje, naplatu i evidenciju.',
                'Zato se ne kreće od kopiranja ekrana, već od razgovora sa ljudima koji taj posao rade.'
            ], ['Fizioterapeutske i druge ordinacije', 'Saloni i studiji', 'Servisi i radionice', 'Treneri, nastavnici i mali projektni timovi'])],
        faq=[
            ('Da li mali tim može da opravda softver po meri?', 'Može ako se važan proces ponavlja dovoljno često i ručni rad stvara stvaran trošak ili greške. Ako je potreba povremena, gotov alat je obično bolji izbor.'),
            ('Da li zaposleni moraju da budu tehnički napredni?', 'Ne. Interfejs treba prilagoditi poslu i jeziku tima, uz kratku obuku i jasne dozvole.'),
            ('Može li sistem da raste sa firmom?', 'Može ako se podaci i uloge dobro postave u prvoj verziji. Rast se planira, ali se funkcije ne prave unapred bez potrebe.')],
        related=['guide-ready-vs-custom', 'guide-digital-scheduling', 'guide-cost']),
}


GUIDES = {
    'guide-cost': dict(slug='vodici/cena-poslovnog-softvera-po-meri/', title='Koliko košta poslovni softver po meri u Srbiji?',
        desc='Od čega zavisi cena poslovnog softvera po meri: obim, korisničke uloge, podaci, integracije, puštanje u rad i održavanje.',
        label='Vodič · Cena i planiranje', h1='Koliko košta poslovni softver <span class="ed">po meri?</span>',
        lead='Cena nije broj funkcija na spisku. Najviše je određuju složenost poslovnih pravila, broj različitih korisnika, kvalitet postojećih podataka i povezivanje sa drugim sistemima.',
        sections=[('Kratak odgovor', ['Jednostavnija prva verzija poslovne aplikacije može krenuti od javne polazne cene BARVIS Studija, dok sistemi sa više uloga, naplatom, migracijom i integracijama zahtevaju poseban obračun. Najbezbedniji način je pisana ponuda po fazama, sa tačno navedenim ekranima i pravilima.'], []),
                  ('Šta najviše utiče na cenu', ['Dva sistema sa istim brojem ekrana mogu imati potpuno različit obim. Kalendar sa jednim zaposlenim nije isto što i raspored više terapeuta sa trajanjem usluga, neradnim danima, podsetnicima i sprečavanjem preklapanja.'], ['Broj korisničkih uloga i dozvola', 'Poslovna pravila i izuzeci', 'Uvoz i čišćenje postojećih podataka', 'Integracije, obaveštenja i dokumenti']),
                  ('Kako držati budžet pod kontrolom', ['Prva verzija treba da reši jedan kompletan tok. Funkcije koje zvuče korisno, ali nisu potrebne za svakodnevni rad, ostavljaju se za kasniju fazu. Ponuda treba da odvoji razvoj, hosting, održavanje i moguće troškove trećih servisa.'], ['Definisati šta mora raditi prvog dana', 'Dogovoriti šta nije deo prve verzije', 'Tražiti cenu po fazi, ne otvoreni spisak želja', 'Planirati podršku i rezervne kopije'])],
        faq=[('Da li se plaća mesečna pretplata?', 'Zavisi od ugovorenog modela. Razvoj, hosting i održavanje treba da budu odvojeno navedeni.'), ('Da li je najjeftinija ponuda najbolja?', 'Ne nužno. Važno je da ponuda jasno opisuje obim, podatke, testiranje, puštanje u rad i odgovornost posle objave.')], related=['custom-software', 'guide-ready-vs-custom']),
    'guide-ready-vs-custom': dict(slug='vodici/gotov-program-ili-softver-po-meri/', title='Gotov program ili softver po meri: kako izabrati?',
        desc='Praktično poređenje gotovog poslovnog programa i softvera po meri za male firme, ordinacije, salone i servise.',
        label='Vodič · Odluka', h1='Gotov program ili <span class="ed">softver po meri?</span>',
        lead='Pravi izbor nije uvek razvoj. Gotov alat je odličan kada odgovara procesu; softver po meri vredi kada posebna pravila stvaraju stvarnu poslovnu prednost ili uklanjaju skup ručni rad.',
        sections=[('Kada izabrati gotov program', ['Gotov program je brži za početak, ima već razvijene standardne funkcije i često niži početni trošak. Dobar je izbor kada firma može da prilagodi proces alatu bez gubitka kvaliteta.'], ['Proces je standardan za delatnost', 'Potrebno je brzo pokretanje', 'Pretplata i ograničenja su prihvatljivi', 'Nema posebnih integracija']),
                  ('Kada razmotriti razvoj po meri', ['Razvoj po meri ima smisla kada tim svakodnevno zaobilazi ograničenja gotovog programa, iste podatke unosi na više mesta ili ima pravila koja direktno utiču na uslugu i naplatu.'], ['Posebne uloge i tokovi odobravanja', 'Više nepovezanih tabela i alata', 'Ručno pravljenje važnih izveštaja', 'Potreba za kontrolom podataka i razvoja']),
                  ('Test pre odluke', ['Izaberite tri najčešća zadatka i pokušajte da ih završite u gotovom programu. Zabeležite vreme, dodatne korake i mesta gde morate da izađete iz sistema. Taj test daje bolju osnovu za odluku od duge liste funkcija.'], ['Zakazivanje ili unos novog posla', 'Promena, otkazivanje ili izuzetak', 'Naplata i pregled otvorenih obaveza', 'Izveštaj koji se zaista koristi'])],
        faq=[('Može li se prvo koristiti gotov program pa kasnije preći?', 'Da. Važno je unapred proveriti mogućnost izvoza podataka i sačuvati doslednu evidenciju.'), ('Da li softver po meri znači da je sve jedinstveno?', 'Ne. Koriste se provereni tehnički obrasci, dok se poslovna pravila i interfejs prilagođavaju vašem radu.')], related=['custom-software', 'small-business', 'guide-cost']),
    'guide-duration': dict(slug='vodici/koliko-traje-izrada-web-aplikacije/', title='Koliko traje izrada web aplikacije?',
        desc='Faze i realni rokovi razvoja web aplikacije: analiza, prototip, razvoj, testiranje, prenos podataka i objava.',
        label='Vodič · Rok', h1='Koliko traje izrada <span class="ed">web aplikacije?</span>',
        lead='Manji alat može biti spreman za nekoliko nedelja, dok se složen poslovni sistem planira u fazama. Rok najviše zavisi od jasnoće procesa, brzine odluka i podataka koji se prenose.',
        sections=[('Šta ulazi u rok', ['Razvoj nije samo pisanje koda. Pre prve upotrebe treba definisati proces, napraviti ključne ekrane, proveriti prava pristupa, testirati izuzetke, pripremiti server i po potrebi preneti podatke.'], ['Analiza i obim', 'Prototip i povratne informacije', 'Razvoj i testiranje', 'Migracija, obuka i objava']),
                  ('Šta najčešće produžava projekat', ['Najveća kašnjenja obično nastaju kada odluke nemaju vlasnika, podaci nisu spremni ili se tokom razvoja stalno dodaju nove obavezne funkcije. Zato se promene odvajaju od dogovorene prve verzije i procenjuju pre rada.'], ['Nejasna pravila i izuzeci', 'Kašnjenje povratnih informacija', 'Nedosledni podaci za uvoz', 'Promena obima bez promene roka']),
                  ('Kako ubrzati bez preskakanja kvaliteta', ['Odredite jednu osobu koja donosi odluke, pripremite realne primere podataka i fokusirajte prvu verziju na jedan kompletan tok. Brzina dolazi iz manjeg i jasnijeg obima, ne iz preskakanja testiranja.'], [])],
        faq=[('Može li rok biti fiksan?', 'Može za jasno definisanu fazu sa navedenim pretpostavkama i rokovima za povratne informacije.'), ('Kada se vidi prva verzija?', 'Ključni ekrani ili prototip treba da budu vidljivi rano, pre nego što je ceo sistem završen.')], related=['web-apps', 'guide-requirements']),
    'guide-digital-scheduling': dict(slug='vodici/digitalizacija-zakazivanja/', title='Kako digitalizovati zakazivanje u ordinaciji, salonu ili servisu?',
        desc='Koraci za prelazak sa sveske, poruka i tabela na zajednički sistem za zakazivanje i evidenciju klijenata.',
        label='Vodič · Zakazivanje', h1='Kako preći sa sveske na <span class="ed">zajednički raspored?</span>',
        lead='Digitalizacija ne počinje izborom boje kalendara. Počinje pravilima: ko zakazuje, koliko usluga traje, gde nastaje preklapanje i šta zaposleni mora da vidi na telefonu.',
        sections=[('Mapirajte sadašnji tok', ['Zapišite od prvog poziva do završene i naplaćene usluge. Uključite promenu termina, kašnjenje, otkazivanje, neradni dan i situaciju kada usluga traje duže od plana.'], ['Ko prima zahtev', 'Ko bira zaposlenog i trajanje', 'Kako se potvrđuje termin', 'Kako se beleže izvršenje i naplata']),
                  ('Odredite jedan izvor istine', ['Ako se deo termina vodi u svesci, deo u porukama, a deo u privatnim kalendarima, novi sistem neće rešiti problem dok se ne dogovori gde je zvanični raspored. Svaka promena mora da se vidi svim relevantnim ljudima.'], ['Zajednički kalendar', 'Jasne uloge i dozvole', 'Istorija promena', 'Mobilni dnevni pregled']),
                  ('Prelazak bez prekida rada', ['Prvo unesite usluge, trajanja, zaposlene i naredne termine. Zatim kratko radite paralelnu proveru i dogovorite datum posle kog je novi sistem jedini važeći izvor. Stara evidencija ostaje arhiva dok se ne proveri prenos.'], [])],
        faq=[('Da li klijenti moraju sami da zakazuju?', 'Ne. Interni sistem može koristiti samo osoblje, a online rezervacije se dodaju kada pravila i kapacitet to dozvoljavaju.'), ('Kako sprečiti duple termine?', 'Sistem mora proveriti zaposlenog, prostor ili opremu i trajanje pre čuvanja termina.')], related=['booking', 'small-business', 'guide-requirements']),
    'guide-requirements': dict(slug='vodici/priprema-za-poslovni-softver/', title='Šta pripremiti pre izrade poslovnog softvera?',
        desc='Praktičan spisak procesa, korisnika, podataka i primera koje treba pripremiti pre razvoja poslovne aplikacije.',
        label='Vodič · Priprema projekta', h1='Šta pripremiti pre razgovora o <span class="ed">poslovnom sistemu?</span>',
        lead='Nije vam potrebna tehnička specifikacija. Mnogo su korisniji stvarni primeri: jedna tabela, jedan tipičan klijent, jedan problematičan slučaj i osoba koja zna zašto se posao radi baš tim redom.',
        sections=[('Proces i ljudi', ['Opišite ko započinje posao, ko ga preuzima, ko odobrava promenu i ko treba samo da vidi rezultat. Uloge su važnije od naziva ekrana.'], ['Glavni korisnici', 'Odluke i odobrenja', 'Najčešći tok', 'Izuzeci i greške']),
                  ('Podaci i dokumenti', ['Pripremite anonimizovane primere tabela, obrazaca, poruka i izveštaja. Ne šaljite stvarne osetljive podatke pre dogovora o bezbednom načinu razmene.'], ['Primer ulaznih podataka', 'Obavezna polja', 'Duplikati i nepotpuni zapisi', 'Izveštaji koji se trenutno koriste']),
                  ('Prioritet prve verzije', ['Odvojite ono bez čega sistem ne može da se koristi od ideja koje bi bile korisne kasnije. Dobar prioritet se može proveriti jasnim pitanjem: koji posao tim mora moći da završi prvog dana?'], [])],
        faq=[('Moram li napisati specifikaciju?', 'Ne. BARVIS može mapirati zahtev kroz razgovor i primere, a zatim ga pretvoriti u pisani obim za potvrdu.'), ('Da li smem poslati podatke klijenata?', 'Ne pre dogovora o bezbednom kanalu i minimalnom potrebnom obimu. Za početak koristite anonimizovane primere.')], related=['custom-software', 'web-apps', 'guide-duration']),
    'guide-excel': dict(slug='vodici/prenos-podataka-iz-excela/', title='Kako preneti podatke iz Excela u novu aplikaciju?',
        desc='Bezbedan proces migracije podataka iz Excel tabela: analiza, čišćenje, mapiranje, probni uvoz, provera i arhiva.',
        label='Vodič · Podaci', h1='Prenos podataka iz Excela <span class="ed">bez nagađanja.</span>',
        lead='Migracija nije samo kopiranje redova. Potrebno je razumeti šta svaka kolona znači, pronaći duplikate i dokazati da novi sistem prikazuje isti poslovni rezultat.',
        sections=[('Popis izvora', ['Prvo se pravi spisak svih tabela, listova i dodatnih evidencija. Često se ispostavi da zvanična tabela nije jedino mesto na kome tim čuva važne informacije.'], ['Naziv i vlasnik tabele', 'Ko je ažurira', 'Koja kolona je identifikator', 'Koji period treba preneti']),
                  ('Čišćenje i mapiranje', ['Za svaku staru kolonu određuje se novo polje, format i pravilo kada vrednost nedostaje. Duplikati se ne brišu automatski bez potvrde, jer slični zapisi ponekad predstavljaju različite klijente ili poslove.'], ['Formati datuma i telefona', 'Prazne vrednosti', 'Duplikati', 'Šifre, statusi i slobodan tekst']),
                  ('Probni uvoz i potvrda', ['Uvoz se prvo izvršava u probnom okruženju. Porede se broj zapisa, zbirne vrednosti i uzorak pojedinačnih klijenata. Tek posle potvrde pravi se završni uvoz i čuva originalna arhiva.'], [])],
        faq=[('Da li treba preneti sve stare podatke?', 'Ne uvek. Često se aktivni podaci prenose u sistem, a stariji period ostavlja u zaštićenoj arhivi.'), ('Koliko traje migracija?', 'Zavisi od broja izvora i doslednosti. Jedna čista tabela je znatno jednostavnija od više verzija bez stabilnog identifikatora.')], related=['automation', 'guide-requirements']),
    'guide-website-cost': dict(slug='vodici/cena-izrade-sajta-novi-sad/', title='Koliko košta izrada sajta u Novom Sadu?',
        desc='Šta utiče na cenu poslovnog sajta: struktura, sadržaj, dizajn, funkcije, jezici, SEO osnova, fotografije i održavanje.',
        label='Vodič · Sajtovi', h1='Koliko košta izrada sajta <span class="ed">u Novom Sadu?</span>',
        lead='Cena sajta zavisi od posla koji treba da obavi: jednostavna prezentacija jedne usluge nije isti projekat kao višejezični sajt sa ponudama, sadržajem i integracijama.',
        sections=[('Šta se zapravo plaća', ['Izrada uključuje strukturu, tekst, dizajn, prilagođavanje telefonu, razvoj, optimizaciju slika, osnovna SEO podešavanja, formu i objavu. Ako neki deo nije uključen, klijent ga mora obezbediti ili platiti odvojeno.'], ['Plan stranica i sadržaja', 'Dizajn i mobilne verzije', 'Razvoj i testiranje', 'Domen, hosting i održavanje']),
                  ('Jedna stranica ili poslovni sajt', ['Landing stranica je dobra kada postoji jedna jasna usluga i jedan cilj. Poslovni sajt ima smisla kada različite grupe traže različite usluge, dokaze i odgovore. Broj stranica nije sam sebi cilj; svaka mora imati razlog i jedinstven sadržaj.'], []),
                  ('SEO nije jednokratno dugme', ['Tehnička osnova omogućava indeksiranje, ali vidljivost zavisi i od konkurencije, korisnog sadržaja, lokalnih i stručnih potvrda i vremena. Ponuda treba jasno da razlikuje tehničku SEO pripremu od kontinuiranog rada na sadržaju i autoritetu.'], [])],
        faq=[('Da li cena uključuje domen i hosting?', 'To treba jasno navesti u ponudi. Domen i hosting su obično periodični troškovi, odvojeni od izrade.'), ('Može li sajt odmah biti prvi na Googleu?', 'Ne postoji pouzdana garancija prvog mesta. Može se napraviti kvalitetna tehnička i sadržajna osnova i zatim meriti napredak.')], related=['sites', 'guide-maintenance']),
    'guide-maintenance': dict(slug='vodici/odrzavanje-web-aplikacije/', title='Šta obuhvata održavanje web aplikacije posle objave?',
        desc='Održavanje aplikacije nakon lansiranja: nadzor, rezervne kopije, bezbednosna ažuriranja, ispravke, podrška i razvoj novih funkcija.',
        label='Vodič · Održavanje', h1='Objava nije kraj <span class="ed">životnog ciklusa.</span>',
        lead='Posle puštanja u rad aplikacija treba nadzor, rezervne kopije, ažuriranja i jasan način prijave problema. Održavanje nije isto što i neograničen razvoj novih funkcija.',
        sections=[('Operativno održavanje', ['Osnovni paket treba da definiše ko prati dostupnost, kako se proveravaju rezervne kopije, kada se primenjuju bezbednosna ažuriranja i kojim putem korisnici prijavljuju problem.'], ['Nadzor rada servisa', 'Rezervne kopije i proba vraćanja', 'Bezbednosne nadogradnje', 'Evidencija i prioritet incidenata']),
                  ('Ispravka ili nova funkcija', ['Greška je ponašanje koje odstupa od dogovorenog i očekivanog rezultata. Nova funkcija menja obim sistema. Ugovor o održavanju treba da objasni šta ulazi u mesečnu podršku, a šta dobija novu procenu.'], []),
                  ('Plan izlaska i vlasništvo', ['Čak i kada saradnja dobro traje, treba znati gde se nalaze kod, podaci, domen i pristupi, kako se pravi izvoz i šta je potrebno za prelazak na drugog održavaoca. To nije nepoverenje, već osnovna poslovna kontinuitet.'], ['Vlasništvo i pristup kodu', 'Dokumentovani server i servisi', 'Izvoz poslovnih podataka', 'Dogovoren proces primopredaje'])],
        faq=[('Da li je održavanje obavezno?', 'Aplikacija može tehnički raditi bez stalnog razvoja, ali server, bezbednost i rezervne kopije ipak zahtevaju odgovornost i periodične provere.'), ('Koliko brzo se rešava problem?', 'Rok zavisi od prioriteta i ugovorenog nivoa podrške. Kritični prekid i manja vizuelna greška ne treba da imaju isti redosled.')], related=['custom-software', 'web-apps', 'guide-cost']),
}


AUTHOR = dict(
    slug='boris-lahos/',
    title='Boris Lahos — BARVIS Studio, Novi Sad',
    desc='Boris Lahos, osnivač BARVIS Studija iz Novog Sada. Razvoj poslovnog softvera, web aplikacija, sajtova i automatizacija.',
    label='Osnivač i autor',
    h1='Boris Lahos — <span class="ed">BARVIS Studio.</span>',
    lead='Projektujem i razvijam poslovne sisteme, web aplikacije i sajtove za male firme i timove. Svaki projekat vodim direktno — od razgovora i strukture do razvoja, objave i podrške.',
    sections=[
        ('O meni', ['Student sam završne godine Računarstva i automatike na Fakultetu tehničkih nauka u Novom Sadu. BARVIS Studio sam postavio kao mali, direktan studio: osoba sa kojom razgovarate o problemu ista je osoba koja projektuje i razvija rešenje.', 'Radim prvenstveno u Python/Django, JavaScript, PostgreSQL i Docker okruženju, ali tehnologiju biram prema održavanju, podacima i načinu na koji će tim koristiti sistem.']),
        ('Šta sam izgradio', ['Fizio Alfa je poslovni sistem za fizioterapeutsku ordinaciju sa zajedničkim kalendarom, kartonima klijenata, naplatom i podsetnicima. BARVIS Focus je sopstveni proizvod za fokus, zadatke, plan dana i analitiku vremena. Oba rada imaju javne studije slučaja sa ekranima i objašnjenjem procesa.']),
        ('Kako pišem vodiče', ['Vodiči na ovom sajtu nastaju iz pitanja koja se pojavljuju pri planiranju stvarnih projekata: obim, cena, rok, prenos podataka, izbor gotovog alata i održavanje. Kada tekst sadrži procenu, ona je označena kao okvirna; kada nedostaje proverljiv rezultat klijenta, ne zamenjujem ga izmišljenom statistikom.'])])


HUB = dict(
    slug='vodici/', title='Vodiči za poslovni softver, web aplikacije i sajtove | BARVIS Studio',
    desc='Praktični vodiči BARVIS Studija o softveru po meri, web aplikacijama, zakazivanju, migraciji podataka, cenama i održavanju.',
    label='Centar znanja', h1='Od pitanja do <span class="ed">bolje odluke.</span>',
    lead='Konkretni vodiči za vlasnike malih firmi i timove koji razmatraju poslovni softver, web aplikaciju, automatizaciju ili novi sajt.')

