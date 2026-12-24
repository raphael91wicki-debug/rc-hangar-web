# Textes français. Placeholders dans BODY : {BETREIBER} {ADRESSE} {EMAIL} {UID} {STAND}

STAND = "24 décembre 2026"

NAV = {"index.html": "Accueil", "handbuch.html": "Manuel", "datenschutz.html": "Confidentialité", "konto-loeschen.html": "Supprimer le compte", "impressum.html": "Mentions légales"}

UI = {
    "sprache": "Langue",
    "hero": 'Votre hangar numérique pour avions et hélicoptères RC. Modèles, composants, sauvegardes de radiocommande, carnet de vol et entretien réunis en un seul endroit. En français, allemand, italien et anglais.',
    "badge": 'Disponible sur Google Play',
    "zum_handbuch": "Manuel d’utilisation",
    "pdf": "Télécharger le PDF",
    "video": "RC-Hangar en vidéo",
    "einblicke": "Aperçu de l’application",
    "screenshot": "Capture d’écran RC-Hangar",
    "nur_de": '<p class="small" style="color:var(--muted)">Les captures d’écran et la vidéo montrent la version allemande de l’application.</p>',
    "404": "Cette page n’existe pas.",
}

CARDS = [
    ('Modèles &amp; composants', 'Saisissez moteur, servos, contrôleur, batteries et récepteur avec date d’achat et prix. Photos et factures directement dans la fiche du modèle.'),
    ('Sauvegardes radio et FBL', 'Rangez en sécurité les fichiers de sauvegarde EdgeTX, Spektrum, Jeti, Futaba, Mikado et autres avec chaque modèle.'),
    ('Carnet de vol &amp; statistiques', 'Enregistrez vos vols avec lieu et durée, consultez le temps de vol total et exportez-le en PDF ou CSV.'),
    ('Entretien &amp; batteries', 'Gardez un œil sur le plan d’entretien, les check-lists et les cycles des batteries. Étiquettes QR pour chaque modèle.'),
    ('Scan IA de factures et de cartes', 'Photographiez une facture ou une carte, l’application reconnaît automatiquement articles, prix, noms et numéros.'),
    ('Vendre &amp; partager', 'Créez une annonce de vente en un clic et partagez vos modèles avec d’autres pilotes.'),
    ('Cloud &amp; plusieurs appareils', 'Sauvegarde cloud chiffrée de bout en bout et synchronisation entre smartphone et tablette. Connexion par e-mail ou avec Google.'),
    ('Verrouillage &amp; confidentialité', 'Vos données restent sur votre appareil. Verrouillage par empreinte, visage ou code, compte supprimable à tout moment dans l’application.'),
    ('To-dos &amp; compendium FSAM', 'Travaux en suspens par modèle et en vue d’ensemble. Le Safety Kompendium de la FSAM est intégré à l’application.'),
]

SHOTS = ["Hangar", "Modèle", "Composants", "Carnet de vol", "Facture IA", "Profil pilote", "Étiquette QR", "Annonce"]

META = {
    "index.html": ("RC-Hangar – L’application pour vos modèles RC", "RC-Hangar gère vos avions et hélicoptères RC : composants, sauvegardes de radiocommande, carnet de vol, entretien et plus encore."),
    "datenschutz.html": ("Politique de confidentialité – RC-Hangar", "Politique de confidentialité de l’application RC-Hangar et du site rc-hangar.ch"),
    "konto-loeschen.html": ("Supprimer le compte et les données – RC-Hangar", "Comment supprimer votre compte RC-Hangar et vos données."),
    "impressum.html": ("Mentions légales – RC-Hangar", "Mentions légales de rc-hangar.ch"),
}

BODY = {}

BODY["datenschutz.html"] = '''
<h1>Politique de confidentialité</h1>
<p class="stand">Version du {STAND}</p>
<p class="small">Traduction de la version allemande. En cas de divergence, la <a href="/datenschutz.html">version allemande</a> fait foi.</p>
<p>La présente politique de confidentialité s’applique à l’application <strong>RC-Hangar</strong> (Android, nom de paquet ch.rchangar.app) et au site rc-hangar.ch. Elle se fonde sur la loi suisse sur la protection des données (LPD) et, dans la mesure où il est applicable, sur le règlement général sur la protection des données de l’UE (RGPD).</p>

<h2>1. Responsable</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>E-mail : {EMAIL}</div>
<p>Pour toute question relative à la protection des données ou pour exercer vos droits, vous pouvez nous contacter à tout moment à cette adresse.</p>

<h2>2. Principe : vos données restent sur votre appareil</h2>
<p>RC-Hangar enregistre vos modèles, composants, photos, documents, sauvegardes de radiocommande, entrées du carnet de vol, profil pilote et toutes les autres données <strong>localement sur votre appareil</strong>. Nous n’y avons pas accès. L’application peut être utilisée sans compte.</p>
<p>Les données ne quittent votre appareil que si vous utilisez activement l’une des fonctions en ligne décrites ci-dessous.</p>

<h2>3. Données traitées</h2>
<h3>3.1 Compte utilisateur (connexion)</h3>
<p>Pour les fonctions en ligne, vous pouvez vous connecter avec votre adresse e-mail (lien de connexion par e-mail) ou avec votre compte Google, et sur iPhone et iPad également avec Apple. Nous enregistrons votre adresse e-mail, un identifiant utilisateur ainsi que la date d’inscription et de dernière connexion. En cas de connexion avec Google ou Apple, nous recevons en plus les informations transmises par le fournisseur (en général le nom et, le cas échéant, la photo de profil) ; nous ne recevons jamais votre mot de passe Google ou Apple. Finalité : fourniture du compte et des fonctions en ligne.</p>
<h3>3.2 Sauvegarde dans le cloud et synchronisation des appareils</h3>
<p>Si vous utilisez la sauvegarde dans le cloud, un fichier de sauvegarde de vos données (y compris photos et fichiers) est déposé dans votre espace de stockage personnel et protégé. La sauvegarde est <strong>chiffrée sur votre appareil avec votre mot de passe de sauvegarde</strong> (de bout en bout) avant d’être envoyée. Nous ne connaissons pas ce mot de passe et ne pouvons pas lire le contenu. Les cinq dernières sauvegardes sont conservées, les plus anciennes sont supprimées automatiquement.</p>
<p>Avec la synchronisation des appareils (Master), plusieurs de vos appareils utilisent la même sauvegarde chiffrée. Un identifiant d’appareil aléatoire est enregistré avec chaque sauvegarde afin que l’application sache de quel appareil provient l’état le plus récent. Tous les appareils doivent utiliser le même mot de passe de sauvegarde.</p>
<h3>3.3 Scan IA de factures et de cartes</h3>
<p>Lorsque vous scannez une facture ou une carte (p. ex. carte d’assurance, de membre ou d’immatriculation), l’image ou le fichier PDF est transmis de manière chiffrée à notre serveur, puis au service d’IA Claude d’Anthropic PBC (États-Unis) pour une analyse automatique. Sont extraits, pour les factures, les articles, prix, vendeur et date, pour les cartes par exemple le nom, le numéro, l’émetteur et la validité. Nous ne conservons pas les images de manière durable ; le résultat est uniquement renvoyé à votre application. Les factures et les cartes contiennent des données personnelles telles que noms et adresses. N’utilisez cette fonction que si vous êtes d’accord.</p>
<h3>3.4 Catalogue commun des fabricants</h3>
<p>Lorsque vous proposez un nouveau fabricant ou type de modèle, ces indications (sans données personnelles) sont vérifiées automatiquement, notamment à l’aide de Claude (Anthropic), puis proposées à tous les utilisateurs en cas de succès.</p>
<h3>3.5 E-mails</h3>
<p>Pour l’envoi des liens de connexion et des communications relatives à l’application, nous utilisons le service d’e-mail Resend. Votre adresse e-mail est transmise à Resend à cet effet.</p>
<h3>3.6 Achats et abonnements</h3>
<p>Les achats (Pro) et abonnements (Master) sont traités via Google Play. Nous ne recevons pas vos données de paiement. Pour gérer vos droits, nous utilisons le service RevenueCat, qui traite un identifiant anonyme et des informations sur l’achat (produit, date, statut). La politique de confidentialité de Google s’applique au traitement des paiements.</p>
<h3>3.7 Autorisations sur l’appareil</h3>
<ul>
<li><strong>Appareil photo et photos :</strong> pour photographier des modèles, des cartes et des factures. Les images restent sur l’appareil, sauf en cas de sauvegarde dans le cloud ou de scan IA.</li>
<li><strong>Localisation :</strong> uniquement pendant l’utilisation et seulement si vous laissez l’application inscrire automatiquement le lieu de vol dans le carnet. La position est enregistrée localement et ne nous est pas transmise.</li>
<li><strong>Fichiers :</strong> pour joindre des sauvegardes et des PDF et pour partager des modèles.</li>
<li><strong>Empreinte digitale, visage ou code (verrouillage de l’app) :</strong> la vérification est effectuée par le système d’exploitation de votre appareil. L’application apprend seulement si le déverrouillage a réussi ; ni l’application ni nous ne recevons de données biométriques.</li>
</ul>
<h3>3.8 Site web</h3>
<p>Le site rc-hangar.ch est diffusé via GitHub Pages (GitHub Inc., États-Unis). Lors de la consultation, des données techniquement nécessaires telles que l’adresse IP, l’heure et la page consultée sont traitées afin d’afficher le site et de le protéger contre les abus. Le site n’utilise ni cookies, ni services d’analyse ou de publicité.</p>

<h2>4. Pas de publicité, pas de suivi</h2>
<p>RC-Hangar ne contient ni publicité ni services de suivi ou d’analyse. Nous ne vendons aucune donnée.</p>

<h2>5. Prestataires et transfert à l’étranger</h2>
<p>Nous faisons appel aux sous-traitants suivants :</p>
<ul>
<li><strong>Supabase Inc.</strong> (États-Unis) : comptes utilisateurs, fonctions serveur, stockage des sauvegardes et du catalogue</li>
<li><strong>Anthropic PBC</strong> (États-Unis) : analyse par IA des factures et des propositions pour le catalogue</li>
<li><strong>Resend</strong> (Plus Five Five Inc., États-Unis) : envoi d’e-mails</li>
<li><strong>RevenueCat Inc.</strong> (États-Unis) : gestion des achats et abonnements</li>
<li><strong>Google</strong> (Google Ireland Ltd. / Google LLC) : Google Play, traitement des paiements, connexion avec Google</li>
<li><strong>Apple</strong> (Apple Inc., États-Unis) : connexion avec Apple sur iPhone et iPad</li>
<li><strong>GitHub Inc.</strong> (États-Unis) : hébergement du site web</li>
</ul>
<p>Des données personnelles peuvent ainsi être transférées dans des pays situés hors de Suisse et de l’EEE, en particulier aux États-Unis. Dans la mesure du possible, le transfert repose sur le Swiss-U.S. ou l’EU-U.S. Data Privacy Framework ou sur les clauses contractuelles types de la Commission européenne reconnues par le PFPDT.</p>

<h2>6. Bases légales (RGPD)</h2>
<p>Dans la mesure où le RGPD est applicable, nous traitons les données pour l’exécution du contrat (art. 6, al. 1, let. b RGPD, p. ex. compte, sauvegarde dans le cloud, achats), sur la base de votre consentement (let. a, p. ex. scan de factures, localisation) et en raison d’intérêts légitimes (let. f, p. ex. exploitation sûre du site web).</p>

<h2>7. Conservation et suppression</h2>
<p>Nous conservons les données du compte et les sauvegardes dans le cloud tant que votre compte existe. Vous pouvez supprimer votre compte à tout moment directement dans l’application (Réglages › Compte &amp; cloud › Supprimer le compte) ; votre connexion et toutes les sauvegardes cloud sont alors supprimées immédiatement. Une demande de suppression par e-mail est traitée dans un délai de 30 jours. Les obligations légales de conservation (p. ex. pour les justificatifs d’achat) sont réservées. Vous supprimez les données locales de votre appareil en désinstallant l’application ou en effaçant ses données. Détails sur la page <a href="konto-loeschen.html">Supprimer le compte</a>.</p>

<h2>8. Vos droits</h2>
<p>Vous avez le droit d’accès, de rectification, d’effacement, de limitation du traitement, de remise ou de portabilité des données ainsi que le droit d’opposition et de retrait d’un consentement. Écrivez-nous à cet effet à {EMAIL}. Vous pouvez en outre déposer une plainte auprès d’une autorité de contrôle, en Suisse auprès du Préposé fédéral à la protection des données et à la transparence (PFPDT, <a href="https://www.edoeb.admin.ch">www.edoeb.admin.ch</a>).</p>

<h2>9. Sécurité des données</h2>
<p>Toutes les connexions entre l’application, le serveur et les prestataires sont chiffrées (HTTPS/TLS). Les sauvegardes dans le cloud sont en outre chiffrées de bout en bout avec votre mot de passe de sauvegarde (AES-256), séparées par utilisateur et accessibles uniquement avec votre compte. Si vous le souhaitez, le verrouillage de l’app protège l’application par empreinte digitale, visage ou code.</p>

<h2>10. Enfants</h2>
<p>RC-Hangar ne s’adresse pas aux enfants de moins de 13 ans. Nous ne traitons pas sciemment de données d’enfants de moins de 13 ans.</p>

<h2>11. Modifications</h2>
<p>Nous pouvons adapter la présente politique de confidentialité, p. ex. lors de nouvelles fonctions. La version publiée sur cette page fait foi.</p>
'''

BODY["konto-loeschen.html"] = '''
<h1>Supprimer le compte et les données</h1>
<p>Cette page explique comment supprimer votre compte de l’application <strong>RC-Hangar</strong> (de {BETREIBER}) et les données associées.</p>

<h2>Directement dans l’application (dès la version 1.9, recommandé)</h2>
<div class="box">
<ol>
<li>Ouvrez RC-Hangar et touchez <strong>Réglages</strong></li>
<li>Ouvrez <strong>Compte &amp; cloud</strong> (vous devez être connecté)</li>
<li>Dans la section Compte, touchez <strong>Supprimer le compte</strong> et confirmez</li>
</ol>
</div>
<p>Votre connexion et toutes les sauvegardes cloud sont supprimées immédiatement et définitivement.</p>

<h2>Par e-mail</h2>
<p>Si vous n’avez plus accès à l’application, envoyez un e-mail à {EMAIL} avec l’objet <strong>Supprimer le compte</strong>, depuis l’adresse avec laquelle vous êtes connecté à RC-Hangar. Nous vous confirmons la suppression par e-mail ; le compte et les données sont entièrement supprimés dans un délai de 30 jours.</p>

<h2>Ce qui est supprimé</h2>
<ul>
<li>Votre compte utilisateur avec adresse e-mail, identifiant utilisateur et les informations de Google ou d’Apple</li>
<li>Toutes les sauvegardes dans votre espace cloud (y compris celles de la synchronisation des appareils)</li>
</ul>

<h2>Ce qui n’est pas supprimé</h2>
<ul>
<li><strong>Données sur votre appareil :</strong> modèles, photos et fichiers sont enregistrés localement et sont conservés lors de la suppression du compte. Vous les supprimez en désinstallant l’application ou en effaçant ses données dans les paramètres Android. Créez au besoin une sauvegarde au préalable.</li>
<li><strong>Entrées du catalogue :</strong> les fabricants et types de modèles que vous avez proposés restent dans le catalogue commun, sans lien avec votre personne.</li>
<li><strong>Abonnements et justificatifs d’achat :</strong> la suppression du compte ne résilie pas un abonnement en cours. Résiliez-le dans le Google Play Store, sous « Abonnements ». Les informations sur les achats sont conservées dans la mesure où Google ou des obligations légales de conservation l’exigent.</li>
</ul>

<h2>Supprimer seulement certaines données</h2>
<p>Si vous souhaitez supprimer uniquement vos sauvegardes cloud et conserver le compte, écrivez-nous à {EMAIL} avec l’objet <strong>Supprimer les sauvegardes cloud</strong>.</p>
'''

BODY["impressum.html"] = '''
<h1>Mentions légales</h1>
<h2>Exploitant</h2>
<div class="box">{BETREIBER}<br>{ADRESSE}<br>Suisse<br><br>E-mail : {EMAIL}</div>
<p>IDE : {UID}</p>

<h2>Exclusion de responsabilité</h2>
<p>Nous vérifions soigneusement le contenu de ce site et de l’application, mais ne garantissons pas son exactitude, son exhaustivité ni son actualité. Toute responsabilité pour des dommages résultant de l’utilisation des informations publiées est exclue dans la mesure permise par la loi. Les exploitants des sites liés sont seuls responsables de leur contenu.</p>

<h2>Droits d’auteur</h2>
<p>Les textes, images, logo et logiciels de RC-Hangar appartiennent à {BETREIBER}. Toute utilisation en dehors de l’application requiert un accord écrit.</p>
'''
