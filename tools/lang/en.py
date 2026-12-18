# English texts. Placeholders in BODY: {BETREIBER} {ADRESSE} {EMAIL} {UID} {STAND}

STAND = "14 December 2026"

NAV = {"index.html": "Home", "handbuch.html": "Manual", "datenschutz.html": "Privacy", "konto-loeschen.html": "Delete account", "impressum.html": "Legal notice"}

UI = {
    "sprache": "Language",
    "hero": "Your digital hangar for RC airplanes and helicopters. Models, components, transmitter backups, flight log and maintenance in one place.",
    "badge": "Coming soon to Google Play",
    "zum_handbuch": "User manual",
    "pdf": "Download PDF",
    "video": "RC-Hangar on video",
    "einblicke": "Inside the app",
    "screenshot": "RC-Hangar screenshot",
    "nur_de": '<p class="small" style="color:var(--muted)">Screenshots and video show the German version of the app.</p>',
    "404": "This page does not exist.",
}

CARDS = [
    ("Models &amp; components", "Record motor, servos, ESC, batteries and receiver with purchase date and price. Photos and invoices right with the model."),
    ("Transmitter and FBL backups", "Keep backup files from EdgeTX, Spektrum, Jeti, Futaba, Mikado and more safely with each model."),
    ("Flight log &amp; statistics", "Log flights with location and flight time, see your total flight time and export it as PDF or CSV."),
    ("Maintenance &amp; batteries", "Keep track of maintenance plans, checklists and battery cycles. QR labels for every model."),
    ("Invoices by scan", "Take a photo of an invoice and the app recognizes items and prices automatically."),
    ("Sell &amp; share", "Create a sales listing at the push of a button and share models with other pilots."),
]

SHOTS = ["Hangar", "Model", "Components", "Flight log", "AI invoice", "Pilot profile", "QR label", "Listing"]

META = {
    "index.html": ("RC-Hangar – The app for your RC models", "RC-Hangar manages your RC airplanes and helicopters: components, transmitter backups, flight log, maintenance and more."),
    "datenschutz.html": ("Privacy policy – RC-Hangar", "Privacy policy of the RC-Hangar app and the website rc-hangar.ch"),
    "konto-loeschen.html": ("Delete account and data – RC-Hangar", "How to delete your RC-Hangar account and your data."),
    "impressum.html": ("Legal notice – RC-Hangar", "Legal notice of rc-hangar.ch"),
}

BODY = {}

BODY["datenschutz.html"] = '''
<h1>Privacy policy</h1>
<p class="stand">Last updated: {STAND}</p>
<p class="small">Translation of the German version. In case of discrepancies, the <a href="/datenschutz.html">German version</a> prevails.</p>
<p>This privacy policy applies to the <strong>RC-Hangar</strong> app (Android, package name ch.rchangar.app) and the website rc-hangar.ch. It is based on the Swiss Federal Act on Data Protection (FADP) and, where applicable, the EU General Data Protection Regulation (GDPR).</p>

<h2>1. Controller</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>Email: {EMAIL}</div>
<p>You can contact us at this address at any time with questions about data protection or to exercise your rights.</p>

<h2>2. Principle: your data stays on your device</h2>
<p>RC-Hangar stores your models, components, photos, documents, transmitter backups, flight log entries, pilot profile and all other information <strong>locally on your device</strong>. We have no access to this data. The app can be used without an account.</p>
<p>Data only leaves your device if you actively use one of the online features described below.</p>

<h2>3. What data we process</h2>
<h3>3.1 User account (sign-in)</h3>
<p>For online features you can sign in with your email address. You receive a sign-in link by email for this purpose. We store your email address, a user ID and the time of registration and last sign-in. Purpose: providing the account and the online features.</p>
<h3>3.2 Cloud backup</h3>
<p>If you use cloud backup, a backup file of your app data (including photos and files) is stored in your personal, protected storage area. Only you can access it with your account. The last five backups are kept; older ones are deleted automatically.</p>
<h3>3.3 Invoice recognition (AI scan)</h3>
<p>When you scan an invoice, the image or PDF file is transmitted in encrypted form to our server and from there to the AI service Claude by Anthropic PBC (USA) for automatic analysis. Items, prices, seller and date are extracted. We do not store the invoice permanently; the result is only returned to your app. Invoices may contain names and addresses. Only use this feature if you agree to this.</p>
<h3>3.4 Shared manufacturer catalog</h3>
<p>When you suggest a new manufacturer or model type, this information (without personal data) is checked automatically, among other things with the help of Claude (Anthropic), and if successful offered to all users as a choice.</p>
<h3>3.5 Emails</h3>
<p>We use the email service Resend to send sign-in links and messages about the app. Your email address is transmitted to Resend for this purpose.</p>
<h3>3.6 Purchases and subscriptions</h3>
<p>Purchases (Pro) and subscriptions (Master) are processed via Google Play. We do not receive your payment details. To manage your entitlements we use the service RevenueCat, which processes an anonymous identifier and information about the purchase (product, time, status). Google’s privacy policy applies to payment processing.</p>
<h3>3.7 Device permissions</h3>
<ul>
<li><strong>Camera and photos:</strong> to photograph models, ID cards and invoices. Images stay on the device, except for cloud backup or invoice scanning.</li>
<li><strong>Location:</strong> only while in use and only if you let the app fill in the flight location in the flight log automatically. The location is stored locally and not transmitted to us.</li>
<li><strong>Files:</strong> to attach backups and PDFs and to share models.</li>
</ul>
<h3>3.8 Website</h3>
<p>The website rc-hangar.ch is served via GitHub Pages (GitHub Inc., USA). When you visit it, technically necessary data such as IP address, time and page visited are processed to deliver the site and protect it against abuse. The website uses no cookies and no analytics or advertising services.</p>

<h2>4. No advertising, no tracking</h2>
<p>RC-Hangar contains no advertising and no tracking or analytics services. We do not sell data.</p>

<h2>5. Service providers and transfers abroad</h2>
<p>We use the following processors:</p>
<ul>
<li><strong>Supabase Inc.</strong> (USA): user accounts, server functions, storage for cloud backups and catalog</li>
<li><strong>Anthropic PBC</strong> (USA): AI analysis of invoices and catalog suggestions</li>
<li><strong>Resend</strong> (Plus Five Five Inc., USA): email delivery</li>
<li><strong>RevenueCat Inc.</strong> (USA): management of purchases and subscriptions</li>
<li><strong>Google</strong> (Google Ireland Ltd. / Google LLC): Google Play, payment processing</li>
<li><strong>GitHub Inc.</strong> (USA): website hosting</li>
</ul>
<p>Personal data may therefore be transferred to countries outside Switzerland and the EEA, in particular to the USA. Where available, transfers are based on the Swiss-U.S. or EU-U.S. Data Privacy Framework or on the European Commission’s standard contractual clauses recognized by the FDPIC.</p>

<h2>6. Legal bases (GDPR)</h2>
<p>Where the GDPR applies, we process data to perform the contract (Art. 6(1)(b) GDPR, e.g. account, cloud backup, purchases), based on your consent (Art. 6(1)(a), e.g. invoice scanning, location) and on legitimate interests (Art. 6(1)(f), e.g. secure operation of the website).</p>

<h2>7. Retention and deletion</h2>
<p>We keep account data and cloud backups as long as your account exists. If you delete your account, the account and all cloud backups are deleted within 30 days. Statutory retention obligations (e.g. for purchase records) remain reserved. You delete local data on your device by uninstalling the app or clearing its data. How to delete your account is explained on the page <a href="konto-loeschen.html">Delete account</a>.</p>

<h2>8. Your rights</h2>
<p>You have the right to access, rectification, erasure, restriction of processing, data portability, and to object to processing and withdraw consent. To do so, write to us at {EMAIL}. You may also lodge a complaint with a supervisory authority; in Switzerland, the Federal Data Protection and Information Commissioner (FDPIC, <a href="https://www.edoeb.admin.ch">www.edoeb.admin.ch</a>).</p>

<h2>9. Data security</h2>
<p>All connections between the app, the server and service providers are encrypted (HTTPS/TLS). Cloud backups are separated per user and only accessible with your account.</p>

<h2>10. Children</h2>
<p>RC-Hangar is not directed at children under 13. We do not knowingly process data of children under 13.</p>

<h2>11. Changes</h2>
<p>We may update this privacy policy, e.g. when adding new features. The version published on this page applies.</p>
'''

BODY["konto-loeschen.html"] = '''
<h1>Delete account and data</h1>
<p>This page explains how to delete your account for the <strong>RC-Hangar</strong> app (by {BETREIBER}) and the associated data.</p>

<h2>How to request deletion</h2>
<div class="box">
<ol>
<li>Send an email to {EMAIL}</li>
<li>Subject: <strong>Delete account</strong></li>
<li>Send the email from the address you use to sign in to RC-Hangar.</li>
</ol>
</div>
<p>We will confirm the deletion by email. Your account and data will be deleted completely within 30 days.</p>

<h2>What is deleted</h2>
<ul>
<li>Your user account with email address and user ID</li>
<li>All cloud backups in your storage area</li>
</ul>

<h2>What is not deleted</h2>
<ul>
<li><strong>Data on your device:</strong> models, photos and files are stored locally. You delete them by uninstalling the app or clearing the app data in Android settings. Create a backup first if needed.</li>
<li><strong>Catalog entries:</strong> manufacturers and model types you suggested remain in the shared catalog without any link to you.</li>
<li><strong>Purchase records:</strong> information about purchases and subscriptions is kept as far as required by Google or statutory retention obligations. You cancel an active subscription in the Google Play Store under “Subscriptions”.</li>
</ul>

<h2>Delete only some data</h2>
<p>If you only want to delete your cloud backups and keep the account, also write to {EMAIL} with the subject <strong>Delete cloud backups</strong>.</p>
'''

BODY["impressum.html"] = '''
<h1>Legal notice</h1>
<h2>Operator</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>Switzerland<br><br>Email: {EMAIL}</div>
<p>UID: {UID}</p>

<h2>Disclaimer</h2>
<p>We check the content of this website and the app carefully but give no guarantee for its accuracy, completeness or timeliness. Liability for damage arising from the use of the published information is excluded to the extent permitted by law. The operators of linked websites are solely responsible for their content.</p>

<h2>Copyright</h2>
<p>Texts, images, logo and software of RC-Hangar belong to {BETREIBER}. Any use outside the app requires written consent.</p>
'''
