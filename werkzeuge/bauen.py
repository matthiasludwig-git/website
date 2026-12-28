#!/usr/bin/env python3
"""Nach jeder Änderung an index.html ausführen: python3 werkzeuge/bauen.py

Schreibt die Kopfdaten (Canonical, Vorschau, strukturierte Daten) in index.html
und baut daraus en/index.html und sitemap.xml. Übersetzungen: werkzeuge/englisch.json.
Fehlt eine Übersetzung, bricht das Skript mit dem fehlenden Text ab.
"""
import html, json, re, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

W = Path(__file__).resolve().parent.parent
URL = 'https://matthias-ludwig.de/'
EN = json.loads((W / 'werkzeuge/englisch.json').read_text('utf-8'))
MONATE = 'January February March April May June July August September October November December'.split()
# Eigennamen und Texte, die auf Englisch gleich bleiben
GLEICH = {'Comedian', 'Speaker', 'Matthias Ludwig', 'Matthias', 'Ludwig', 'Clips', 'Newsletter', 'English Shows', 'Solo', 'Mix Shows', 'Tickets', 'Hamburg',
          'Stuttgart', 'Marne', 'Kaarst', 'Darmstadt', 'English', 'Instagram', 'YouTube', 'TikTok', 'Booking', 'Management:',
          'Der Kulturlotse', ', Björn Harwarth', 'DE', 'EN', 'Deutsch', 'Read this page in English', 'Amorbach', 'Zehntscheuer',
          'Obernburg', 'Kleinkunstbühne Kochsmühle', 'Mönchengladbach', 'Komische Nacht', 'Baden-Württemberg', 'Berlin',
          'Brandenburg', 'Bremen', 'Saarland', 'Schleswig-Holstein',
          'All shows are in German unless marked English.'}
fehlt = []


def uebersetze(s):
    if s in EN:
        return EN[s]
    m = re.fullmatch(r'(\d\d:\d\d) Uhr, (.+)', s)  # 20:00 Uhr, Rosenau
    if m:
        return f'{m[1]}, {m[2]}'
    # Adressen, Zahlen, Telefonnummern und Mailadressen bleiben
    if s in GLEICH or re.search(r'\d{5} \w', s) or not re.search(r'[^\W\d]{2}', s) or '(at)' in s:
        return s
    m = re.fullmatch(r'(.+), (\d\d)\.(\d\d)\.(\d{4})', s)  # Hamburg, 30.03.2027
    if m:
        return f'{uebersetze(m[1])}, {int(m[2])} {MONATE[int(m[3]) - 1]} {m[4]}'
    fehlt.append(s)
    return s


def solo_termine(seite):
    """Solo-Termine mit Ort und Uhrzeit als Event-Daten"""
    for li in re.findall(r'<li class="termin".*?</li>', seite, re.S):
        datum = re.search(r'data-datum="([^"]+)"', li)[1]
        ort = re.search(r'<h3>([^<]+?)\s*<', li)[1]
        zeit = re.search(r'<p>(\d\d:\d\d) Uhr, ([^<]+)</p>', li)
        if not zeit:
            continue
        klein = re.search(r'<p class="klein">([^<]*)</p>', li)
        adr = re.match(r'(.+?), (\d{5}) ([^.]+)', klein[1]) if klein else None
        adresse = {'@type': 'PostalAddress', 'addressLocality': ort, 'addressCountry': 'DE'}
        if adr:
            adresse |= {'streetAddress': adr[1], 'postalCode': adr[2]}
        beginn = datetime.fromisoformat(f'{datum}T{zeit[1]}').replace(tzinfo=ZoneInfo('Europe/Berlin'))
        e = {'@type': 'ComedyEvent', 'name': f'Matthias Ludwig live in {ort}', 'startDate': beginn.isoformat(),
             'inLanguage': 'en' if 'class="englisch"' in li else 'de',
             'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
             'location': {'@type': 'Place', 'name': html.unescape(zeit[2]), 'address': adresse},
             'image': URL + 'img/vorschau.jpg', 'performer': {'@id': URL + '#person'}}
        ticket = re.search(r'<a class="knopf" href="([^"]+)"', li)
        if ticket:
            e |= {'url': ticket[1], 'offers': {'@type': 'Offer', 'url': ticket[1]}}
        yield e


def kopfdaten(seite, en):
    adresse = URL + ('en/' if en else '')
    titel = re.search(r'<title>(.*?)</title>', seite)[1]
    text = re.search(r'<meta name="description" content="(.*?)">', seite)[1]
    if en:
        titel, text = EN[titel], EN[text]
    person = {'@type': 'Person', '@id': URL + '#person', 'name': 'Matthias Ludwig', 'url': URL,
              'jobTitle': ['Comedian', 'Host', 'Speaker', 'Actor'] if en else ['Comedian', 'Moderator', 'Speaker', 'Schauspieler'], 'description': text,
              'image': URL + 'img/vorschau.jpg', 'knowsLanguage': ['de', 'en'],
              'sameAs': ['https://www.instagram.com/matthias_ludwig', 'https://www.instagram.com/matthiasludwigcomedy',
                         'https://www.youtube.com/@matthias_ludwig', 'https://www.tiktok.com/@matthias.ludwig',
                         'https://www.filmmakers.eu/de/actors/matthias-ludwig']}
    website = {'@type': 'WebSite', '@id': URL + '#website', 'url': URL, 'name': 'Matthias Ludwig',
               'inLanguage': ['de', 'en'], 'publisher': {'@id': URL + '#person'}}
    daten = {'@context': 'https://schema.org', '@graph': [website, person, *solo_termine(seite)]}
    return f'''<link rel="canonical" href="{adresse}">
<link rel="alternate" hreflang="de" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}en/">
<link rel="alternate" hreflang="x-default" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Matthias Ludwig">
<meta property="og:locale" content="{'en_GB' if en else 'de_DE'}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{text}">
<meta property="og:url" content="{adresse}">
<meta property="og:image" content="{URL}img/vorschau.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(daten, ensure_ascii=False, indent=1)}
</script>'''


def setze_kopf(ziel, quelle, en):
    return re.sub(r'(<!-- kopfdaten -->\n).*?(<!-- /kopfdaten -->)', lambda m: m[1] + kopfdaten(quelle, en) + '\n' + m[2], ziel, count=1, flags=re.S)


def englisch(de):
    kopf, rumpf = de.split('<body>', 1)
    # Die englischen Clips stehen auf Instagram, nicht auf YouTube
    rumpf, n = re.subn(r'<a class="textlink"[^>]*>Alle Clips auf YouTube</a>', '<a class="textlink" href="https://www.instagram.com/matthiasludwigcomedy" rel="noopener" target="_blank">Mehr Clips auf Instagram</a>', rumpf)
    assert n == 1, 'Link über den Clips nicht gefunden'
    # Die englische Seite hat eigene Clips, ihr Platz wird erst nach dem Übersetzen gefüllt
    rumpf = re.sub(r'<ul class="clips">.*?</ul>', '<ul class="clips"></ul>', rumpf, count=1, flags=re.S)

    def text(m):
        roh = m[1]
        s = roh.strip()
        return '>' + (roh.replace(s, uebersetze(s)) if s else roh) + '<'

    def datum(m):
        _, monat, tag = m[1].split('-')
        return f'{m[0][:m[0].index("zahl")]}zahl">{int(tag)} {MONATE[int(monat) - 1][:3]}<'

    def mixdatum(m):
        jahr, monat, tag = m[1].split('-')
        return f'data-datum="{m[1]}"><p class="tag">{int(tag)} {MONATE[int(monat) - 1]} {jahr}<'

    rumpf = re.sub(r'>([^<>]+)(?=<)', lambda m: text(m)[:-1], rumpf)
    rumpf = re.sub(r'data-datum="([^"]+)"><p class="datum"><span class="zahl">[^<]*<', datum, rumpf)
    rumpf = re.sub(r'data-datum="([^"]+)"><p class="tag">[^<]*<', mixdatum, rumpf)
    rumpf = re.sub(r'\b(alt|placeholder|aria-label)="([^"]+)"', lambda m: f'{m[1]}="{uebersetze(m[2])}"', rumpf)
    rumpf = re.sub(r'<a class="auch-englisch".*?</a>\n', '', rumpf)
    rumpf = rumpf.replace('instagram.com/matthias_ludwig', 'instagram.com/matthiasludwigcomedy').replace('#deutsch"', '#english"')
    rumpf = rumpf.replace('id="nl-sprache" value="de"', 'id="nl-sprache" value="en"')
    rumpf = rumpf.replace('<a href="./" hreflang="de" lang="de" aria-label="Deutsch" aria-current="true">', '<a href="../" hreflang="de" lang="de" aria-label="Deutsch">')
    rumpf = rumpf.replace('<a href="en/" hreflang="en" lang="en" aria-label="English">', '<a href="./" hreflang="en" lang="en" aria-label="English" aria-current="true">')
    kopf = kopf.replace('<html lang="de">', '<html lang="en">')
    kopf = re.sub(r'(<title>)(.*?)(</title>)', lambda m: m[1] + EN[m[2]] + m[3], kopf)
    kopf = re.sub(r'(<meta name="description" content=")(.*?)(">)', lambda m: m[1] + EN[m[2]] + m[3], kopf)
    rumpf = rumpf.replace('<ul class="clips"></ul>', (W / 'werkzeuge/clips-en.html').read_text('utf-8').strip())
    seite = setze_kopf(kopf, de, True) + '<body>' + rumpf
    return re.sub(r'\b(src|srcset|href)="(img/|fonts/|style\.css|mail\.js|seite\.js|impressum|datenschutz)', r'\1="../\2', seite)


quelle = (W / 'index.html').read_text('utf-8')
de = setze_kopf(quelle, quelle, False)
en = englisch(de)
if fehlt:
    sys.exit('Übersetzung fehlt in werkzeuge/englisch.json:\n' + '\n'.join(dict.fromkeys(fehlt)))
(W / 'index.html').write_text(de, 'utf-8')
(W / 'en').mkdir(exist_ok=True)
(W / 'en/index.html').write_text(en, 'utf-8')
alternativen = ''.join(f'<xhtml:link rel="alternate" hreflang="{s}" href="{URL}{p}"/>' for s, p in (('de', ''), ('en', 'en/')))
(W / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + ''.join(f'<url><loc>{URL}{p}</loc>{alternativen}</url>\n' for p in ('', 'en/')) + '</urlset>\n', 'utf-8')
print('index.html, en/index.html und sitemap.xml geschrieben')
