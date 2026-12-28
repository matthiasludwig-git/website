# Website von Matthias Ludwig

Statische Seite ohne Build-Schritt. GitHub Pages veröffentlicht den Branch `main`, jede Änderung dort ist nach kurzer Zeit online.

- `index.html`: Inhalte, englische Übersetzungen (Baustein `EN`), Solo-Termine (`<li class="termin">`) und Mix Shows (Liste `mixed`)
- `newsletter-danke.html`: Seite nach dem Bestätigen des Newsletters, in Brevo als Weiterleitung eingetragen
- `mail.js`: setzt die Mailadressen erst im Browser zusammen (Schutz vor Sammel-Bots)
- `sprache.js`: Sprachumschalter der Unterseiten
- `impressum.html`, `datenschutz.html`: Rechtstexte, je ein Block pro Sprache (`data-s`)
- `style.css`: Gestaltung
- `img/`, `fonts/`: Bilder und Schriften

Neue deutsche Texte brauchen einen passenden Eintrag in `EN`, sonst bleiben sie in der englischen Fassung deutsch. Vergangene Termine blendet die Seite selbst aus.

Vor dem Umschalten auf die eigene Domain: `noindex` in `index.html`, `impressum.html` und `datenschutz.html` entfernen.
