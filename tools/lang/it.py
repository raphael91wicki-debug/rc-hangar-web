# Testi italiani. Segnaposto in BODY: {BETREIBER} {ADRESSE} {EMAIL} {UID} {STAND}

STAND = "24 dicembre 2026"

NAV = {"index.html": "Home", "handbuch.html": "Manuale", "datenschutz.html": "Privacy", "konto-loeschen.html": "Elimina account", "impressum.html": "Note legali"}

UI = {
    "sprache": "Lingua",
    "hero": 'Il tuo hangar digitale per aerei ed elicotteri RC. Modelli, componenti, backup della radio, libretto di volo e manutenzione in un unico posto. In italiano, tedesco, francese e inglese.',
    "badge": 'Disponibile su Google Play',
    "zum_handbuch": "Manuale d’uso",
    "pdf": "Scarica il PDF",
    "video": "RC-Hangar in video",
    "einblicke": "Uno sguardo all’app",
    "screenshot": "Screenshot RC-Hangar",
    "nur_de": '<p class="small" style="color:var(--muted)">Gli screenshot e il video mostrano la versione tedesca dell’app.</p>',
    "404": "Questa pagina non esiste.",
}

CARDS = [
    ('Modelli &amp; componenti', 'Registra motore, servi, regolatore, batterie e ricevente con data d’acquisto e prezzo. Foto e fatture direttamente nel modello.'),
    ('Backup radio e FBL', 'Conserva in modo sicuro i file di backup di EdgeTX, Spektrum, Jeti, Futaba, Mikado e altri insieme al modello.'),
    ('Libretto di volo &amp; statistiche', 'Registra i voli con luogo e durata, visualizza il tempo di volo totale ed esportalo in PDF o CSV.'),
    ('Manutenzione &amp; batterie', 'Tieni d’occhio piano di manutenzione, checklist e cicli delle batterie. Etichette QR per ogni modello.'),
    ('Scansione IA di fatture e tessere', 'Fotografa una fattura o una tessera, l’app riconosce automaticamente articoli, prezzi, nomi e numeri.'),
    ('Vendere &amp; condividere', 'Crea un annuncio di vendita con un tocco e condividi i modelli con altri piloti.'),
    ('Cloud &amp; più dispositivi', 'Backup nel cloud crittografato end-to-end e sincronizzazione tra smartphone e tablet. Accesso via e-mail o con Google.'),
    ('Blocco app &amp; privacy', 'I tuoi dati restano sul tuo dispositivo. Blocco con impronta, volto o PIN, account eliminabile in qualsiasi momento nell’app.'),
    ('To-do &amp; compendio FSAM', 'Lavori in sospeso per modello e in una panoramica di tutti i modelli. Il Safety Kompendium della FSAM è integrato nell’app.'),
]

SHOTS = ["Hangar", "Modello", "Componenti", "Libretto di volo", "Fattura IA", "Profilo pilota", "Etichetta QR", "Annuncio"]

META = {
    "index.html": ("RC-Hangar – L’app per i tuoi modelli RC", "RC-Hangar gestisce i tuoi aerei ed elicotteri RC: componenti, backup della radio, libretto di volo, manutenzione e altro."),
    "datenschutz.html": ("Informativa sulla privacy – RC-Hangar", "Informativa sulla privacy dell’app RC-Hangar e del sito rc-hangar.ch"),
    "konto-loeschen.html": ("Eliminare account e dati – RC-Hangar", "Come eliminare il tuo account RC-Hangar e i tuoi dati."),
    "impressum.html": ("Note legali – RC-Hangar", "Note legali di rc-hangar.ch"),
}

BODY = {}

BODY["datenschutz.html"] = '''
<h1>Informativa sulla privacy</h1>
<p class="stand">Versione del {STAND}</p>
<p class="small">Traduzione della versione tedesca. In caso di divergenze fa fede la <a href="/datenschutz.html">versione tedesca</a>.</p>
<p>La presente informativa si applica all’app <strong>RC-Hangar</strong> (Android, nome del pacchetto ch.rchangar.app) e al sito rc-hangar.ch. Si basa sulla legge svizzera sulla protezione dei dati (LPD) e, se applicabile, sul regolamento generale sulla protezione dei dati dell’UE (GDPR).</p>

<h2>1. Titolare del trattamento</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>E-mail: {EMAIL}</div>
<p>Per domande sulla protezione dei dati o per esercitare i tuoi diritti puoi contattarci in qualsiasi momento a questo indirizzo.</p>

<h2>2. Principio: i tuoi dati restano sul tuo dispositivo</h2>
<p>RC-Hangar salva i tuoi modelli, componenti, foto, documenti, backup della radio, voci del libretto di volo, profilo pilota e tutti gli altri dati <strong>localmente sul tuo dispositivo</strong>. Non abbiamo accesso a questi dati. L’app può essere usata senza account.</p>
<p>I dati lasciano il tuo dispositivo solo se utilizzi attivamente una delle funzioni online descritte di seguito.</p>

<h2>3. Quali dati trattiamo</h2>
<h3>3.1 Account utente (accesso)</h3>
<p>Per le funzioni online puoi accedere con il tuo indirizzo e-mail (link di accesso via e-mail) o con il tuo account Google, su iPhone e iPad anche con Apple. Salviamo il tuo indirizzo e-mail, un ID utente e la data di registrazione e dell’ultimo accesso. Con l’accesso tramite Google o Apple riceviamo inoltre i dati trasmessi dal fornitore (di solito nome ed eventualmente immagine del profilo); la tua password Google o Apple non la riceviamo mai. Scopo: fornire l’account e le funzioni online.</p>
<h3>3.2 Backup nel cloud e sincronizzazione dispositivi</h3>
<p>Se usi il backup nel cloud, un file di backup dei dati dell’app (incluse foto e file) viene salvato nel tuo spazio di archiviazione personale e protetto. Il backup viene <strong>crittografato sul tuo dispositivo con la tua password di backup</strong> (end-to-end) prima del caricamento. Non conosciamo questa password e non possiamo leggerne il contenuto. Vengono conservati gli ultimi cinque backup; quelli più vecchi vengono eliminati automaticamente.</p>
<p>Con la sincronizzazione dei dispositivi (Master) più dispositivi tuoi usano lo stesso backup crittografato. A tal fine con ogni backup viene salvato un identificativo casuale del dispositivo, così l’app riconosce da quale dispositivo proviene lo stato più recente. Tutti i dispositivi devono usare la stessa password di backup.</p>
<h3>3.3 Scansione IA di fatture e tessere</h3>
<p>Quando scansioni una fattura o una tessera (ad es. tessera assicurativa, di socio o di registrazione), l’immagine o il file PDF viene trasmesso in forma cifrata al nostro server e da lì al servizio di IA Claude di Anthropic PBC (USA) per l’analisi automatica. Vengono estratti per le fatture articoli, prezzi, venditore e data, per le tessere ad esempio nome, numero, emittente e validità. Non conserviamo le immagini in modo permanente; il risultato viene restituito solo alla tua app. Fatture e tessere contengono dati personali come nomi e indirizzi. Usa questa funzione solo se sei d’accordo.</p>
<h3>3.4 Catalogo comune dei produttori</h3>
<p>Quando proponi un nuovo produttore o tipo di modello, questi dati (senza dati personali) vengono verificati automaticamente, tra l’altro con l’aiuto di Claude (Anthropic), e in caso di esito positivo proposti a tutti gli utenti.</p>
<h3>3.5 E-mail</h3>
<p>Per l’invio dei link di accesso e delle comunicazioni sull’app utilizziamo il servizio e-mail Resend. A tal fine il tuo indirizzo e-mail viene trasmesso a Resend.</p>
<h3>3.6 Acquisti e abbonamenti</h3>
<p>Gli acquisti (Pro) e gli abbonamenti (Master) sono gestiti tramite Google Play. Non riceviamo i tuoi dati di pagamento. Per gestire le tue autorizzazioni utilizziamo il servizio RevenueCat, che tratta un identificativo anonimo e informazioni sull’acquisto (prodotto, data, stato). Per l’elaborazione dei pagamenti vale l’informativa sulla privacy di Google.</p>
<h3>3.7 Autorizzazioni sul dispositivo</h3>
<ul>
<li><strong>Fotocamera e foto:</strong> per fotografare modelli, tessere e fatture. Le immagini restano sul dispositivo, salvo in caso di backup nel cloud o scansione IA.</li>
<li><strong>Posizione:</strong> solo durante l’uso e solo se lasci che l’app inserisca automaticamente il luogo di volo nel libretto. La posizione viene salvata localmente e non ci viene trasmessa.</li>
<li><strong>File:</strong> per allegare backup e PDF e per condividere modelli.</li>
<li><strong>Impronta digitale, volto o PIN (blocco app):</strong> la verifica è eseguita dal sistema operativo del dispositivo. L’app sa solo se lo sblocco è riuscito; né l’app né noi riceviamo dati biometrici.</li>
</ul>
<h3>3.8 Sito web</h3>
<p>Il sito rc-hangar.ch è distribuito tramite GitHub Pages (GitHub Inc., USA). Durante la visita vengono trattati dati tecnicamente necessari come indirizzo IP, ora e pagina visitata, per fornire il sito e proteggerlo da abusi. Il sito non utilizza cookie né servizi di analisi o pubblicità.</p>

<h2>4. Niente pubblicità, niente tracciamento</h2>
<p>RC-Hangar non contiene pubblicità né servizi di tracciamento o analisi. Non vendiamo dati.</p>

<h2>5. Fornitori e trasferimento all’estero</h2>
<p>Ci avvaliamo dei seguenti responsabili del trattamento:</p>
<ul>
<li><strong>Supabase Inc.</strong> (USA): account utente, funzioni server, archiviazione dei backup e del catalogo</li>
<li><strong>Anthropic PBC</strong> (USA): analisi IA di fatture e proposte per il catalogo</li>
<li><strong>Resend</strong> (Plus Five Five Inc., USA): invio di e-mail</li>
<li><strong>RevenueCat Inc.</strong> (USA): gestione di acquisti e abbonamenti</li>
<li><strong>Google</strong> (Google Ireland Ltd. / Google LLC): Google Play, elaborazione dei pagamenti, accesso con Google</li>
<li><strong>Apple</strong> (Apple Inc., USA): accesso con Apple su iPhone e iPad</li>
<li><strong>GitHub Inc.</strong> (USA): hosting del sito web</li>
</ul>
<p>I dati personali possono quindi essere trasferiti in paesi al di fuori della Svizzera e del SEE, in particolare negli USA. Ove possibile, il trasferimento si basa sullo Swiss-U.S. o EU-U.S. Data Privacy Framework oppure sulle clausole contrattuali standard della Commissione europea riconosciute dall’IFPDT.</p>

<h2>6. Basi giuridiche (GDPR)</h2>
<p>Se si applica il GDPR, trattiamo i dati per l’esecuzione del contratto (art. 6 par. 1 lett. b GDPR, ad es. account, backup nel cloud, acquisti), sulla base del tuo consenso (lett. a, ad es. scansione fatture, posizione) e per legittimi interessi (lett. f, ad es. funzionamento sicuro del sito).</p>

<h2>7. Conservazione e cancellazione</h2>
<p>Conserviamo i dati dell’account e i backup nel cloud finché il tuo account esiste. Puoi eliminare l’account in qualsiasi momento direttamente nell’app (Impostazioni › Account e cloud › Elimina account); il tuo accesso e tutti i backup nel cloud vengono eliminati immediatamente. Una richiesta di cancellazione via e-mail viene evasa entro 30 giorni. Restano riservati gli obblighi legali di conservazione (ad es. per le ricevute d’acquisto). I dati locali sul dispositivo li elimini disinstallando l’app o cancellandone i dati. Dettagli nella pagina <a href="konto-loeschen.html">Elimina account</a>.</p>

<h2>8. I tuoi diritti</h2>
<p>Hai diritto di accesso, rettifica, cancellazione, limitazione del trattamento, consegna o portabilità dei dati, nonché di opposizione e di revoca del consenso. Scrivici a {EMAIL}. Puoi inoltre presentare reclamo a un’autorità di controllo; in Svizzera all’Incaricato federale della protezione dei dati e della trasparenza (IFPDT, <a href="https://www.edoeb.admin.ch">www.edoeb.admin.ch</a>).</p>

<h2>9. Sicurezza dei dati</h2>
<p>Tutte le connessioni tra app, server e fornitori sono cifrate (HTTPS/TLS). I backup nel cloud sono inoltre crittografati end-to-end con la tua password di backup (AES-256), separati per utente e accessibili solo con il tuo account. Se lo desideri, il blocco app protegge l’app con impronta digitale, volto o PIN.</p>

<h2>10. Minori</h2>
<p>RC-Hangar non è destinata a bambini di età inferiore a 13 anni. Non trattiamo consapevolmente dati di bambini sotto i 13 anni.</p>

<h2>11. Modifiche</h2>
<p>Possiamo modificare la presente informativa, ad es. in caso di nuove funzioni. Fa fede la versione pubblicata su questa pagina.</p>
'''

BODY["konto-loeschen.html"] = '''
<h1>Eliminare account e dati</h1>
<p>Questa pagina spiega come eliminare il tuo account dell’app <strong>RC-Hangar</strong> (di {BETREIBER}) e i dati associati.</p>

<h2>Direttamente nell’app (dalla versione 1.9, consigliato)</h2>
<div class="box">
<ol>
<li>Apri RC-Hangar e tocca <strong>Impostazioni</strong></li>
<li>Apri <strong>Account e cloud</strong> (devi aver effettuato l’accesso)</li>
<li>Nella sezione Account tocca <strong>Elimina account</strong> e conferma</li>
</ol>
</div>
<p>Il tuo accesso e tutti i backup nel cloud vengono eliminati subito e definitivamente.</p>

<h2>Via e-mail</h2>
<p>Se non hai più accesso all’app, scrivi un’e-mail a {EMAIL} con oggetto <strong>Elimina account</strong>, dall’indirizzo con cui hai effettuato l’accesso a RC-Hangar. Ti confermiamo la cancellazione via e-mail; account e dati vengono eliminati completamente entro 30 giorni.</p>

<h2>Cosa viene eliminato</h2>
<ul>
<li>Il tuo account utente con indirizzo e-mail, ID utente e i dati di Google o Apple</li>
<li>Tutti i backup nel tuo spazio cloud (anche quelli della sincronizzazione dispositivi)</li>
</ul>

<h2>Cosa non viene eliminato</h2>
<ul>
<li><strong>Dati sul tuo dispositivo:</strong> modelli, foto e file sono salvati localmente e restano dopo l’eliminazione dell’account. Li elimini disinstallando l’app o cancellando i dati dell’app nelle impostazioni di Android. Se necessario, crea prima un backup.</li>
<li><strong>Voci del catalogo:</strong> i produttori e i tipi di modello che hai proposto restano nel catalogo comune, senza riferimento alla tua persona.</li>
<li><strong>Abbonamenti e ricevute:</strong> l’eliminazione dell’account non disdice un abbonamento in corso. Disdicilo nel Google Play Store alla voce «Abbonamenti». Le informazioni sugli acquisti vengono conservate nella misura richiesta da Google o da obblighi legali di conservazione.</li>
</ul>

<h2>Eliminare solo alcuni dati</h2>
<p>Se vuoi eliminare solo i backup nel cloud e mantenere l’account, scrivici a {EMAIL} con oggetto <strong>Elimina backup cloud</strong>.</p>
'''

BODY["impressum.html"] = '''
<h1>Note legali</h1>
<h2>Gestore</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>Svizzera<br><br>E-mail: {EMAIL}</div>
<p>IDI: {UID}</p>

<h2>Esclusione di responsabilità</h2>
<p>Verifichiamo con cura i contenuti di questo sito e dell’app, ma non garantiamo la loro correttezza, completezza e attualità. È esclusa, nella misura consentita dalla legge, ogni responsabilità per danni derivanti dall’uso delle informazioni pubblicate. Dei contenuti dei siti collegati sono responsabili esclusivamente i rispettivi gestori.</p>

<h2>Diritti d’autore</h2>
<p>Testi, immagini, logo e software di RC-Hangar appartengono a {BETREIBER}. Qualsiasi utilizzo al di fuori dell’app richiede un consenso scritto.</p>
'''
