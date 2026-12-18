# rc-hangar.ch

Statische Webseite der App RC-Hangar (GitHub Pages): Startseite, Datenschutz, Konto löschen, Impressum.
Reines HTML/CSS, kein Build. Domain über die Datei `CNAME`.

## Sprachen

Deutsch im Wurzelordner, Übersetzungen in `fr/`, `it/`, `en/`. Seiten nicht von Hand ändern, sondern Texte in `tools/lang/<sprache>.py` anpassen und `python3 tools/build.py` ausführen. Der Generator ersetzt auch Kopf- und Fusszeile jeder `handbuch.html` (Sprachumschalter); solange eine Übersetzung des Handbuchs fehlt, verlinkt er auf das deutsche.
