# Deutsche Texte (Original). Platzhalter in BODY: {BETREIBER} {ADRESSE} {EMAIL} {UID} {STAND}

STAND = "14. Dezember 2026"

NAV = {"index.html": "Start", "handbuch.html": "Handbuch", "datenschutz.html": "Datenschutz", "konto-loeschen.html": "Konto löschen", "impressum.html": "Impressum"}

UI = {'sprache': 'Sprache', 'hero': 'Dein digitaler Hangar für RC-Flugzeuge und Helikopter. Modelle, Komponenten, Sender-Backups, Flugbuch und Wartung an einem Ort.', 'badge': 'Jetzt im Google Play Store', 'zum_handbuch': 'Zum Benutzerhandbuch', 'pdf': 'PDF herunterladen', 'video': 'RC-Hangar im Video', 'einblicke': 'Einblicke in die App', 'screenshot': 'Screenshot RC-Hangar', '404': 'Diese Seite gibt es leider nicht.'}

CARDS = [
    ('Modelle &amp; Komponenten', 'Motor, Servos, Regler, Akkus und Empfänger mit Kaufdatum und Preis erfassen. Fotos und Rechnungen direkt beim Modell.'),
    ('Sender- und FBL-Backups', 'Backup-Dateien von EdgeTX, Spektrum, Jeti, Futaba, Mikado und mehr sicher beim Modell ablegen.'),
    ('Flugbuch &amp; Statistik', 'Flüge mit Ort und Flugzeit festhalten, Gesamtflugzeit sehen und als PDF oder CSV exportieren.'),
    ('Wartung &amp; Akkus', 'Wartungsplan, Checklisten und Akku-Zyklen im Blick behalten. QR-Etiketten für jedes Modell.'),
    ('Rechnungen per Scan', 'Rechnung fotografieren, die App erkennt Artikel und Preise automatisch.'),
    ('Verkaufen &amp; Teilen', 'Verkaufsinserat per Knopfdruck erstellen und Modelle mit anderen Piloten teilen.'),
]

SHOTS = ['Hangar', 'Modell', 'Komponenten', 'Flug-Logbuch', 'KI-Rechnung', 'Pilotenprofil', 'QR-Etikette', 'Inserat']

META = {
    'index.html': ('RC-Hangar – Die App für deine RC-Modelle', 'RC-Hangar verwaltet deine RC-Flugzeuge und Helikopter: Komponenten, Sender-Backups, Flugbuch, Wartung und mehr.'),
    'datenschutz.html': ('Datenschutzerklärung – RC-Hangar', 'Datenschutzerklärung der App RC-Hangar und der Webseite rc-hangar.ch'),
    'konto-loeschen.html': ('Konto und Daten löschen – RC-Hangar', 'So löschst du dein RC-Hangar-Konto und deine Daten.'),
    'impressum.html': ('Impressum – RC-Hangar', 'Impressum von rc-hangar.ch'),
}

BODY = {}

BODY['datenschutz.html'] = '''
<h1>Datenschutzerklärung</h1>
<p class="stand">Stand: {STAND}</p>
<p>Diese Datenschutzerklärung gilt für die App <strong>RC-Hangar</strong> (Android, Paketname ch.rchangar.app) und die Webseite rc-hangar.ch. Sie richtet sich nach dem Schweizer Datenschutzgesetz (DSG) und, soweit anwendbar, nach der EU-Datenschutz-Grundverordnung (DSGVO).</p>

<h2>1. Verantwortlich</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>E-Mail: {EMAIL}</div>
<p>Bei Fragen zum Datenschutz oder zur Ausübung deiner Rechte kannst du dich jederzeit an diese Adresse wenden.</p>

<h2>2. Grundsatz: Deine Daten bleiben auf deinem Gerät</h2>
<p>RC-Hangar speichert deine Modelle, Komponenten, Fotos, Dokumente, Sender-Backups, Flugbuch-Einträge, Pilotenprofil und alle weiteren Angaben <strong>lokal auf deinem Gerät</strong>. Wir haben auf diese Daten keinen Zugriff. Die App kann ohne Konto genutzt werden.</p>
<p>Daten verlassen dein Gerät nur, wenn du eine der unten beschriebenen Online-Funktionen aktiv nutzt.</p>

<h2>3. Welche Daten wir bearbeiten</h2>
<h3>3.1 Benutzerkonto (Anmeldung)</h3>
<p>Für Online-Funktionen kannst du dich mit deiner E-Mail-Adresse anmelden. Du erhältst dazu einen Anmeldelink per E-Mail. Wir speichern deine E-Mail-Adresse, eine Benutzer-ID sowie Zeitpunkt der Registrierung und der letzten Anmeldung. Zweck: Bereitstellung des Kontos und der Online-Funktionen.</p>
<h3>3.2 Cloud-Sicherung</h3>
<p>Wenn du die Cloud-Sicherung nutzt, wird eine Sicherungsdatei deiner App-Daten (inkl. Fotos und Dateien) in deinem persönlichen, geschützten Speicherbereich abgelegt. Nur du hast mit deinem Konto Zugriff darauf. Es werden die letzten fünf Sicherungen aufbewahrt, ältere werden automatisch gelöscht.</p>
<h3>3.3 Rechnungserkennung (KI-Scan)</h3>
<p>Wenn du eine Rechnung scannst, wird das Bild bzw. die PDF-Datei verschlüsselt an unseren Server und von dort zur automatischen Auswertung an den KI-Dienst Claude der Anthropic PBC (USA) übermittelt. Ausgelesen werden Artikel, Preise, Händler und Datum. Die Rechnung wird von uns nicht dauerhaft gespeichert; das Ergebnis wird nur an deine App zurückgegeben. Rechnungen können Namen und Adressen enthalten. Nutze die Funktion nur, wenn du damit einverstanden bist.</p>
<h3>3.4 Gemeinsamer Hersteller-Katalog</h3>
<p>Wenn du einen neuen Hersteller oder Modelltyp vorschlägst, werden diese Angaben (ohne persönliche Daten) automatisch geprüft, unter anderem mit Hilfe von Claude (Anthropic), und bei Erfolg allen Nutzern als Auswahl angeboten.</p>
<h3>3.5 E-Mails</h3>
<p>Für den Versand von Anmeldelinks und Mitteilungen zur App nutzen wir den E-Mail-Dienst Resend. Dazu wird deine E-Mail-Adresse an Resend übermittelt.</p>
<h3>3.6 Käufe und Abonnements</h3>
<p>Käufe (Pro) und Abonnements (Master) werden über Google Play abgewickelt. Zahlungsdaten erhalten wir nicht. Zur Verwaltung deiner Berechtigungen wird der Dienst RevenueCat genutzt, der eine anonyme Kennung und Informationen zum Kauf (Produkt, Zeitpunkt, Status) bearbeitet. Für die Zahlungsabwicklung gilt die Datenschutzerklärung von Google.</p>
<h3>3.7 Berechtigungen auf dem Gerät</h3>
<ul>
<li><strong>Kamera und Fotos:</strong> zum Fotografieren von Modellen, Ausweisen und Rechnungen. Die Bilder bleiben auf dem Gerät, ausser bei Cloud-Sicherung oder Rechnungsscan.</li>
<li><strong>Standort:</strong> nur während der Nutzung und nur, wenn du den Flugort im Flugbuch automatisch eintragen lässt. Der Standort wird lokal gespeichert und nicht an uns übermittelt.</li>
<li><strong>Dateien:</strong> zum Anhängen von Backups, PDFs und zum Teilen von Modellen.</li>
</ul>
<h3>3.8 Webseite</h3>
<p>Die Webseite rc-hangar.ch wird über GitHub Pages (GitHub Inc., USA) ausgeliefert. Beim Aufruf werden technisch notwendige Daten wie IP-Adresse, Zeitpunkt und aufgerufene Seite verarbeitet, um die Seite auszuliefern und vor Missbrauch zu schützen. Die Webseite verwendet keine Cookies, keine Analyse- oder Werbedienste.</p>

<h2>4. Keine Werbung, kein Tracking</h2>
<p>RC-Hangar enthält keine Werbung und keine Tracking- oder Analysedienste. Wir verkaufen keine Daten.</p>

<h2>5. Dienstleister und Übermittlung ins Ausland</h2>
<p>Wir setzen folgende Auftragsbearbeiter ein:</p>
<ul>
<li><strong>Supabase Inc.</strong> (USA): Benutzerkonten, Server-Funktionen, Speicher für Cloud-Sicherungen und Katalog</li>
<li><strong>Anthropic PBC</strong> (USA): KI-Auswertung von Rechnungen und Katalogvorschlägen</li>
<li><strong>Resend</strong> (Plus Five Five Inc., USA): E-Mail-Versand</li>
<li><strong>RevenueCat Inc.</strong> (USA): Verwaltung von Käufen und Abonnements</li>
<li><strong>Google</strong> (Google Ireland Ltd. / Google LLC): Google Play, Zahlungsabwicklung</li>
<li><strong>GitHub Inc.</strong> (USA): Hosting der Webseite</li>
</ul>
<p>Dabei können Personendaten in Länder ausserhalb der Schweiz und des EWR übermittelt werden, insbesondere in die USA. Die Übermittlung erfolgt, soweit verfügbar, gestützt auf das Swiss-U.S. bzw. EU-U.S. Data Privacy Framework oder auf die Standardvertragsklauseln der EU-Kommission, die vom EDÖB anerkannt sind.</p>

<h2>6. Rechtsgrundlagen (DSGVO)</h2>
<p>Soweit die DSGVO anwendbar ist, bearbeiten wir Daten zur Vertragserfüllung (Art. 6 Abs. 1 lit. b DSGVO, z.B. Konto, Cloud-Sicherung, Käufe), auf Grundlage deiner Einwilligung (lit. a, z.B. Rechnungsscan, Standort) und aufgrund berechtigter Interessen (lit. f, z.B. sicherer Betrieb der Webseite).</p>

<h2>7. Aufbewahrung und Löschung</h2>
<p>Kontodaten und Cloud-Sicherungen speichern wir, solange dein Konto besteht. Wenn du dein Konto löschst, werden Konto und alle Cloud-Sicherungen innerhalb von 30 Tagen gelöscht. Gesetzliche Aufbewahrungspflichten (z.B. für Kaufbelege) bleiben vorbehalten. Lokale Daten auf deinem Gerät löschst du, indem du die App deinstallierst oder die App-Daten löschst. Wie du dein Konto löschst, steht auf der Seite <a href="konto-loeschen.html">Konto löschen</a>.</p>

<h2>8. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Bearbeitung, Datenherausgabe bzw. -übertragung sowie auf Widerspruch und Widerruf einer Einwilligung. Schreib uns dazu an {EMAIL}. Du kannst dich zudem bei einer Aufsichtsbehörde beschweren, in der Schweiz beim Eidgenössischen Datenschutz- und Öffentlichkeitsbeauftragten (EDÖB, <a href="https://www.edoeb.admin.ch">www.edoeb.admin.ch</a>).</p>

<h2>9. Datensicherheit</h2>
<p>Alle Verbindungen zwischen App, Server und Dienstleistern sind verschlüsselt (HTTPS/TLS). Cloud-Sicherungen sind pro Benutzer getrennt und nur mit deinem Konto zugänglich.</p>

<h2>10. Kinder</h2>
<p>RC-Hangar richtet sich nicht an Kinder unter 13 Jahren. Wir bearbeiten wissentlich keine Daten von Kindern unter 13 Jahren.</p>

<h2>11. Änderungen</h2>
<p>Wir können diese Datenschutzerklärung anpassen, z.B. bei neuen Funktionen. Es gilt die jeweils auf dieser Seite veröffentlichte Fassung.</p>
'''

BODY['konto-loeschen.html'] = '''
<h1>Konto und Daten löschen</h1>
<p>Auf dieser Seite erfährst du, wie du dein Konto bei der App <strong>RC-Hangar</strong> (von {BETREIBER}) und die zugehörigen Daten löschen kannst.</p>

<h2>So beantragst du die Löschung</h2>
<div class="box">
<ol>
<li>Schreib eine E-Mail an {EMAIL}</li>
<li>Betreff: <strong>Konto löschen</strong></li>
<li>Sende die E-Mail von der Adresse, mit der du in RC-Hangar angemeldet bist.</li>
</ol>
</div>
<p>Wir bestätigen dir die Löschung per E-Mail. Dein Konto und deine Daten werden innerhalb von 30 Tagen vollständig gelöscht.</p>

<h2>Was gelöscht wird</h2>
<ul>
<li>Dein Benutzerkonto mit E-Mail-Adresse und Benutzer-ID</li>
<li>Alle Cloud-Sicherungen in deinem Speicherbereich</li>
</ul>

<h2>Was nicht gelöscht wird</h2>
<ul>
<li><strong>Daten auf deinem Gerät:</strong> Modelle, Fotos und Dateien sind lokal gespeichert. Du löschst sie, indem du die App deinstallierst oder in den Android-Einstellungen die App-Daten löschst. Lege vorher bei Bedarf eine Datensicherung an.</li>
<li><strong>Katalogeinträge:</strong> Hersteller und Modelltypen, die du vorgeschlagen hast, bleiben ohne Bezug zu deiner Person im gemeinsamen Katalog.</li>
<li><strong>Kaufbelege:</strong> Angaben zu Käufen und Abonnements werden aufbewahrt, soweit Google oder gesetzliche Aufbewahrungspflichten dies verlangen. Ein laufendes Abo kündigst du im Google Play Store unter „Abos“.</li>
</ul>

<h2>Nur einzelne Daten löschen</h2>
<p>Möchtest du nur deine Cloud-Sicherungen löschen und das Konto behalten, schreib uns ebenfalls an {EMAIL} mit dem Betreff <strong>Cloud-Sicherungen löschen</strong>.</p>
'''

BODY['impressum.html'] = '''
<h1>Impressum</h1>
<h2>Betreiber</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>Schweiz<br><br>E-Mail: {EMAIL}</div>
<p>UID: {UID}</p>

<h2>Haftungsausschluss</h2>
<p>Wir prüfen die Inhalte dieser Webseite und der App sorgfältig, übernehmen aber keine Gewähr für Richtigkeit, Vollständigkeit und Aktualität. Haftungsansprüche wegen Schäden, die durch die Nutzung der veröffentlichten Informationen entstehen, sind ausgeschlossen, soweit gesetzlich zulässig. Für Inhalte verlinkter Webseiten sind ausschliesslich deren Betreiber verantwortlich.</p>

<h2>Urheberrechte</h2>
<p>Texte, Bilder, Logo und Software von RC-Hangar gehören {BETREIBER}. Jede Verwendung ausserhalb der App bedarf der schriftlichen Zustimmung.</p>
'''
