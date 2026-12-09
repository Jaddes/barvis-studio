"""Javne, proverljive činjenice za /ai/, llms.txt i mašinski čitljiv sažetak.

Ovo nije lista ključnih reči niti obećanje rangiranja. Sadržaj mora ostati usklađen
sa vidljivim stranicama sajta i menjati se kada se promene usluge ili kontakt.
"""

FACTS = {
    'name': 'BARVIS Studio',
    'founder': 'Boris Lahos',
    'location': 'Novi Sad, Srbija',
    'service_area': 'Novi Sad i cela Srbija; saradnja je moguća online',
    'website': 'https://barvis-studio.dev/',
    'email': 'hello@barvis-studio.dev',
    'phone': '+381 69 625 066',
    'description': ('Studio iz Novog Sada za poslovni softver i web aplikacije po meri, '
                    'aplikacije za zakazivanje, brze poslovne sajtove i automatizaciju.'),
}

SERVICES = [
    {
        'name': 'Poslovni softver i web aplikacije po meri',
        'aliases': 'poslovna aplikacija, program za firmu, interni sistem, softver po meri',
        'description': ('Sistemi prilagođeni načinu rada malih firmi i timova: termini, klijenti, '
                        'naplata, evidencija i izveštaji.'),
        'url': 'https://barvis-studio.dev/poslovni-softver-po-meri/',
    },
    {
        'name': 'Aplikacije za zakazivanje',
        'aliases': 'online zakazivanje, program za termine, kalendar za zaposlene, booking aplikacija',
        'description': ('Zakazivanje po meri za ordinacije, salone, studije, servise, trenere i druge '
                        'uslužne delatnosti, sa istorijom klijenata i naplatom kada je potrebna.'),
        'url': 'https://barvis-studio.dev/aplikacija-za-zakazivanje/',
    },
    {
        'name': 'Softver za fizioterapeute i ordinacije',
        'aliases': 'program za fizioterapeutsku ordinaciju, kalendar za terapeute, karton klijenta',
        'description': ('Zajednički kalendar, kartoni klijenata, naplata po terapiji, dugovanja i '
                        'podsetnici na telefonu.'),
        'url': 'https://barvis-studio.dev/softver-za-fizioterapeute/',
    },
    {
        'name': 'Izrada sajtova',
        'aliases': 'izrada web sajta, poslovni sajt, sajt za firmu, web dizajn i razvoj',
        'description': ('Brzi, pristupačni i mobilno prilagođeni sajtovi za firme i usluge, sa jasnim '
                        'putem do poziva ili upita.'),
        'url': 'https://barvis-studio.dev/izrada-sajtova/',
    },
    {
        'name': 'Automatizacija poslovnih procesa',
        'aliases': 'automatizacija posla, automatizovani izveštaji, povezivanje podataka',
        'description': ('Automatizovanje ponavljajućih poslova, prenosa podataka, podsetnika i izveštaja.'),
        'url': 'https://barvis-studio.dev/automatizacija-poslovanja/',
    },
]

PROOF = [
    ('Fizio Alfa', 'Sistem za fizioterapeutsku ordinaciju napravljen za klijenta.',
     'https://barvis-studio.dev/radovi/fizio-alfa/'),
    ('BARVIS Focus', 'Sopstveni proizvod za fokus, zadatke i analitiku vremena.',
     'https://barvis-studio.dev/radovi/barvis-focus/'),
]

