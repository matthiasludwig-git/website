# Website von Matthias Ludwig

Statische Seite. GitHub Pages veröffentlicht den Branch `main`, jede Änderung dort ist nach kurzer Zeit online.

- `index.html`: deutsche Startseite mit Solo-Terminen (`<li class="termin">`) und Mix Shows (Liste `mixliste`)
- `en/index.html`, `sitemap.xml`: **nicht von Hand ändern**, sie entstehen aus `index.html`
- `werkzeuge/bauen.py`: nach jeder Änderung an `index.html` ausführen (`python3 werkzeuge/bauen.py`)
- `werkzeuge/englisch.json`: Übersetzungen, links Deutsch, rechts Englisch
- `werkzeuge/clips-en.html`: Clips der englischen Seite, die deutschen stehen in `index.html`
- `seite.js`: Skript beider Startseiten (Newsletter, vergangene Termine, Sprachwahl)
- `404.html`, `robots.txt`: wirken erst auf der eigenen Domain
- `newsletter-danke.html`: Seite nach dem Bestätigen des Newsletters, in Brevo als Weiterleitung eingetragen
- `mail.js`: setzt die Mailadressen erst im Browser zusammen (Schutz vor Sammel-Bots)
- `sprache.js`: Sprachumschalter der Unterseiten
- `impressum.html`, `datenschutz.html`: Rechtstexte, je ein Block pro Sprache (`data-s`)
- `style.css`: Gestaltung
- `img/`, `fonts/`: Bilder und Schriften

Neue deutsche Texte brauchen einen Eintrag in `werkzeuge/englisch.json` (Eigennamen in `GLEICH` in `bauen.py`), sonst bricht `bauen.py` ab. Vergangene Termine blendet die Seite selbst aus.

Vor dem Umschalten auf die eigene Domain: `noindex` in `index.html`, `impressum.html` und `datenschutz.html` entfernen.
