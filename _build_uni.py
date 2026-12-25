#!/usr/bin/env python3
"""The university programme page in the 8 app languages. Styles and logo live in _uni_style.html and _uni_logo.txt.
Run by _build.py (or on its own). Jekyll skips files starting with _, so these aren't published."""
from pathlib import Path

import _lang
import _build_legal

ROOT = Path(__file__).parent
SITE = "https://mjoselli.github.io/postural-fit/"
PLAY = "https://play.google.com/store/apps/details?id=fit.postural.app"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfmbp_o1miTPe2YIzMLSmimPviVpAwgsGnd5zM7FXJ9nbbreQ/viewform"
ORDER = ["en", "pt", "es", "fr", "de", "it", "nl", "pl"]
NAMES = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "de": "Deutsch", "it": "Italiano",
         "nl": "Nederlands", "pl": "Polski"}
PATH = {"en": "university/", "pt": "universidades/", "es": "es/universidades/", "fr": "fr/universites/",
        "de": "de/hochschulen/", "it": "it/universita/", "nl": "nl/onderwijs/", "pl": "pl/uczelnie/"}
HOME = {l: ("" if l == "en" else f"{l}/") for l in ORDER}
# The posture assessment guide (_build_guide.py imports this file, so its paths are repeated here).
GUIDE = {"en": "posture-assessment/", "pt": "avaliacao-postural/", "es": "es/evaluacion-postural/", "fr": "fr/bilan-postural/",
         "de": "de/haltungsanalyse/", "it": "it/valutazione-posturale/", "nl": "nl/houdingsanalyse/", "pl": "pl/ocena-postawy/"}
GUIDE_LABEL = {"en": "Posture assessment guide", "pt": "Guia de avaliação postural", "es": "Guía de evaluación postural",
               "fr": "Guide du bilan postural", "de": "Leitfaden Haltungsanalyse", "it": "Guida alla valutazione posturale",
               "nl": "Gids houdingsanalyse", "pl": "Przewodnik po ocenie postawy"}
CODE = '<span class="code">EDU·XXXX·XXXX·XXXX</span>'

T = {
"en": dict(
  title="postural.fit for Universities", eyebrow="University programme",
  h1="A year of <em>Pro</em> for physical therapy students and teachers",
  lede="Each student or teacher requests their own code with their institution's email, activates it on their phone and uses the full postural.fit for a year, free.",
  ask="Request my code", play="Get it on Google Play", readout_label="Examples of angles measured in the app",
  readout=[("CVA", "48.6°"), ("R shoulder higher", "2.2°"), ("L Q-angle", "15.1°"), ("R rearfoot", "valgus 13.0°")],
  get="What students and teachers get", free_tag="Already in the free plan",
  free=["30 posture angles from photos, including CVA, Q-angle and pelvic tilt", "Anatomical points placed automatically, adjustable with a finger",
        "Joint angles from photos: shoulder, elbow, hip, knee and ankle", "Heel alignment: neutral, valgus or varus",
        "Body map with focus areas rated 1 to 10", "Before-and-after image ready for Instagram", "PDF reports, up to 3 clients"],
  pro_tag="With the code: Pro for 1 year",
  pro=["Unlimited clients, for the whole class and clinical placements", "Before and after side by side in every comparison",
       "Trend charts across 3 to 6 exams", "PDFs with the teaching clinic's name and logo"],
  class_h="How to use it in class",
  uses=[("Posture assessment practice", "Students photograph classmates from the front, side and back and discuss the angles the app calculates."),
        ("Teaching clinic and placements", "Document patients over the semester and show progress with before and after and with charts."),
        ("Assignments and theses", "Standardized records, with the same views and the same angles, exported as PDF.")],
  how="How it works",
  steps=[("You request your code", 'Through the <a href="{FORM}">request form</a>, with your name, institution and course, whether you are a student or a teacher, and your institutional email (for example name@university.edu). Personal email such as Gmail, Hotmail or Outlook isn\'t accepted. Teachers can share the form with their class.'),
         ("The code arrives at your institutional email", f"It's a personal code starting with EDU, in the format {CODE}, and can be activated until 31 December of the year given in the email."),
         ("You activate it on your phone", "It takes less than a minute. See the steps below.")],
  android='<span class="path">Settings › Upgrade to Pro › I have a university code</span>. Enter the code and tap Apply. No card is needed, and nothing is charged after the year.',
  iphone="The iPhone version is coming soon to the App Store. iPhone users will get an App Store code, redeemed in Settings › Upgrade to Pro › Redeem Code.",
  rules_h="Programme rules",
  rules=[("Who", "Students and teachers of physical therapy courses, including teaching clinics."), ("Length", "1 year of Pro from activation. Each code works only once."),
         ("Email", "Requests are made with the email of the educational institution, and the code is sent there. Requests from personal email aren't accepted."),
         ("Code validity", "Can be activated until 31 December of the code's year."),
         ("Use", "One code per person, for your own phone. The code is personal: don't share or post it."), ("Cost", "None, for the institution or for students and teachers.")],
  priv_h="Privacy in the classroom",
  priv=["Photos, clients and exams stay on the phone. No account, and backup is optional (off by default).", "Each person's photo consent is recorded and shown on the report.",
        "Faces are pixelated on reports and shared images."],
  cta_h="Studying or teaching physical therapy?", cta="Requesting takes a minute. Use your institution's email; the code is sent there.",
  disclaimer="postural.fit is a documentation and teaching tool. It is not a medical device and does not diagnose, treat or prevent any condition. Angles are estimates based on points the professional checks.",
  site="postural.fit website", privacy="Privacy",
),
"pt": dict(
  title="postural.fit Universidades", eyebrow="Programa universitário",
  h1="Um ano de <em>Pro</em> para quem estuda e ensina fisioterapia",
  lede="Cada aluno ou professor pede o próprio código com o e-mail da instituição, ativa no celular e usa o postural.fit completo durante um ano, sem pagar nada.",
  ask="Pedir meu código", play="Baixar no Google Play", readout_label="Exemplos de ângulos medidos no app",
  readout=[("CVA", "48,6°"), ("Ombro D mais alto", "2,2°"), ("Ângulo Q E", "15,1°"), ("Retropé D", "valgo 13,0°")],
  get="O que alunos e professores recebem", free_tag="Já no plano grátis",
  free=["30 ângulos posturais por foto, com CVA, ângulo Q e inclinação pélvica", "Pontos anatômicos marcados automaticamente, ajustáveis com o dedo",
        "Goniometria por foto: ombro, cotovelo, quadril, joelho e tornozelo", "Alinhamento do calcanhar: neutro, valgo ou varo",
        "Mapa corporal com pontos de atenção de 1 a 10", "Imagem de antes e depois pronta para o Instagram", "Relatório em PDF, até 3 clientes"],
  pro_tag="Com o código: Pro por 1 ano",
  pro=["Clientes ilimitados, para a turma inteira e o estágio", "Antes e depois lado a lado em todas as comparações",
       "Evolução em gráficos de 3 a 6 exames", "PDF com o nome e o logo da clínica-escola"],
  class_h="Como usar em aula",
  uses=[("Prática de avaliação postural", "Os alunos fotografam colegas em vista anterior, lateral e posterior e discutem os ângulos que o app calcula."),
        ("Clínica-escola e estágio", "Documente pacientes ao longo do semestre e mostre a evolução com antes e depois e com gráficos."),
        ("Trabalhos e TCC", "Registros padronizados, com as mesmas vistas e os mesmos ângulos, exportados em PDF.")],
  how="Como funciona",
  steps=[("Você pede o seu código", 'Pelo <a href="{FORM}">formulário de pedido</a>, com seu nome, instituição e curso, se você é aluno ou professor, e o seu e-mail institucional (por exemplo nome@universidade.edu.br). E-mails pessoais, como Gmail, Hotmail ou Outlook, não são aceitos. Professores podem divulgar o formulário para a turma.'),
         ("O código chega no seu e-mail institucional", f"É um código pessoal que começa com EDU, no formato {CODE}, e pode ser ativado até 31 de dezembro do ano informado no e-mail."),
         ("Você ativa no seu celular", "Leva menos de um minuto. Veja o caminho abaixo.")],
  android='<span class="path">Ajustes › Assinar o Pro › Tenho um código universitário</span>. Digite o código e toque em Aplicar. Não pede cartão, e nada é cobrado depois do ano.',
  iphone="A versão para iPhone chega em breve à App Store. Quem usa iPhone vai receber um código da App Store, que se ativa em Ajustes › Assinar o Pro › Resgatar código.",
  rules_h="Regras do programa",
  rules=[("Para quem", "Alunos e professores de cursos de fisioterapia, inclusive de clínicas-escola."), ("Duração", "1 ano de Pro a partir da ativação. Cada código funciona uma única vez."),
         ("E-mail", "O pedido é feito com o e-mail da instituição de ensino, e o código é enviado para ele. Pedidos com e-mail pessoal não são aceitos."),
         ("Validade do código", "Pode ser ativado até 31 de dezembro do ano do código."),
         ("Uso", "Um código por pessoa, para o seu próprio celular. O código é pessoal: não compartilhe nem publique."), ("Custo", "Nenhum, para a instituição nem para alunos e professores.")],
  priv_h="Privacidade em sala de aula",
  priv=["Fotos, clientes e exames ficam no celular. Não há conta, e o backup é opcional (vem desligado).", "O consentimento de foto de cada pessoa fica registrado e aparece no relatório.",
        "Os rostos são pixelados nos relatórios e nas imagens compartilhadas."],
  cta_h="Estuda ou ensina fisioterapia?", cta="O pedido leva um minuto. Use o e-mail da sua instituição; o código chega nele.",
  disclaimer="O postural.fit é uma ferramenta de documentação e ensino. Não é um dispositivo médico e não diagnostica, trata nem previne nenhuma condição. Os ângulos são estimativas a partir de pontos conferidos pelo profissional.",
  site="Site do postural.fit", privacy="Privacidade",
),
"es": dict(
  title="postural.fit Universidades", eyebrow="Programa universitario",
  h1="Un año de <em>Pro</em> para quien estudia y enseña fisioterapia",
  lede="Cada estudiante o profesor pide su propio código con el correo de su institución, lo activa en el teléfono y usa postural.fit completo durante un año, sin pagar nada.",
  ask="Pedir mi código", play="Descargar en Google Play", readout_label="Ejemplos de ángulos medidos en la app",
  readout=[("CVA", "48,6°"), ("Hombro D más alto", "2,2°"), ("Ángulo Q I", "15,1°"), ("Retropié D", "valgo 13,0°")],
  get="Qué reciben estudiantes y profesores", free_tag="Ya en el plan gratis",
  free=["30 ángulos posturales por foto, con CVA, ángulo Q e inclinación pélvica", "Puntos anatómicos marcados automáticamente, ajustables con el dedo",
        "Goniometría con fotos: hombro, codo, cadera, rodilla y tobillo", "Alineación del talón: neutro, valgo o varo",
        "Mapa corporal con puntos de atención del 1 al 10", "Imagen de antes y después lista para Instagram", "Informe PDF, hasta 3 pacientes"],
  pro_tag="Con el código: Pro por 1 año",
  pro=["Pacientes ilimitados, para toda la clase y las prácticas", "Antes y después lado a lado en todas las comparaciones",
       "Evolución en gráficas de 3 a 6 evaluaciones", "PDF con el nombre y el logo de la clínica universitaria"],
  class_h="Cómo usarlo en clase",
  uses=[("Práctica de evaluación postural", "Los estudiantes fotografían a sus compañeros de frente, de perfil y de espalda y comentan los ángulos que calcula la app."),
        ("Clínica universitaria y prácticas", "Documenta pacientes durante el semestre y muestra la evolución con antes y después y con gráficas."),
        ("Trabajos y tesis", "Registros estandarizados, con las mismas vistas y los mismos ángulos, exportados en PDF.")],
  how="Cómo funciona",
  steps=[("Pides tu código", 'Con el <a href="{FORM}">formulario de solicitud</a>, con tu nombre, institución y carrera, si eres estudiante o profesor, y tu correo institucional (por ejemplo nombre@universidad.edu). No se aceptan correos personales como Gmail, Hotmail u Outlook. Los profesores pueden compartir el formulario con la clase.'),
         ("El código llega a tu correo institucional", f"Es un código personal que empieza por EDU, con el formato {CODE}, y se puede activar hasta el 31 de diciembre del año indicado en el correo."),
         ("Lo activas en tu teléfono", "Lleva menos de un minuto. Mira los pasos abajo.")],
  android='<span class="path">Ajustes › Suscribirse a Pro › Tengo un código universitario</span>. Escribe el código y toca Aplicar. No pide tarjeta y no se cobra nada después del año.',
  iphone="La versión para iPhone llegará pronto a la App Store. Quien use iPhone recibirá un código de la App Store, que se activa en Ajustes › Suscribirse a Pro › Canjear código.",
  rules_h="Reglas del programa",
  rules=[("Para quién", "Estudiantes y profesores de carreras de fisioterapia, incluidas las clínicas universitarias."), ("Duración", "1 año de Pro desde la activación. Cada código funciona una sola vez."),
         ("Correo", "La solicitud se hace con el correo de la institución educativa, y el código se envía a ese correo. No se aceptan solicitudes con correo personal."),
         ("Validez del código", "Se puede activar hasta el 31 de diciembre del año del código."),
         ("Uso", "Un código por persona, para tu propio teléfono. El código es personal: no lo compartas ni lo publiques."), ("Costo", "Ninguno, ni para la institución ni para estudiantes y profesores.")],
  priv_h="Privacidad en el aula",
  priv=["Las fotos, los pacientes y las evaluaciones se quedan en el teléfono. Sin cuenta, y la copia de seguridad es opcional (viene desactivada).", "El consentimiento de imagen de cada persona queda registrado y aparece en el informe.",
        "Los rostros se pixelan en los informes y en las imágenes compartidas."],
  cta_h="¿Estudias o enseñas fisioterapia?", cta="La solicitud lleva un minuto. Usa el correo de tu institución; el código llega a ese correo.",
  disclaimer="postural.fit es una herramienta de documentación y enseñanza. No es un dispositivo médico y no diagnostica, trata ni previene ninguna condición. Los ángulos son estimaciones basadas en puntos revisados por el profesional.",
  site="Sitio de postural.fit", privacy="Privacidad",
),
"fr": dict(
  title="postural.fit Universités", eyebrow="Programme universitaire",
  h1="Un an de <em>Pro</em> pour les étudiants et enseignants en kinésithérapie",
  lede="Chaque étudiant ou enseignant demande son propre code avec l'adresse e-mail de son établissement, l'active sur son téléphone et utilise postural.fit au complet pendant un an, gratuitement.",
  ask="Demander mon code", play="Télécharger sur Google Play", readout_label="Exemples d'angles mesurés dans l'appli",
  readout=[("ACV", "48,6°"), ("Épaule D plus haute", "2,2°"), ("Angle Q G", "15,1°"), ("Arrière-pied D", "valgus 13,0°")],
  get="Ce que reçoivent étudiants et enseignants", free_tag="Déjà dans la version gratuite",
  free=["30 angles posturaux sur photo, dont l'ACV, l'angle Q et la bascule du bassin", "Repères anatomiques placés automatiquement, ajustables du doigt",
        "Angles articulaires sur photo : épaule, coude, hanche, genou et cheville", "Alignement du talon : neutre, valgus ou varus",
        "Silhouette avec points d'attention de 1 à 10", "Image avant/après prête pour Instagram", "Rapport PDF, jusqu'à 3 patients"],
  pro_tag="Avec le code : Pro pendant 1 an",
  pro=["Patients illimités, pour toute la promo et les stages", "Avant et après côte à côte dans toutes les comparaisons",
       "Tendance en graphiques sur 3 à 6 examens", "PDF avec le nom et le logo de la clinique universitaire"],
  class_h="Comment l'utiliser en cours",
  uses=[("Pratique du bilan postural", "Les étudiants photographient leurs camarades de face, de profil et de dos et discutent des angles calculés par l'appli."),
        ("Clinique universitaire et stages", "Documentez des patients tout au long du semestre et montrez les progrès avec l'avant/après et les graphiques."),
        ("Travaux et mémoires", "Des relevés standardisés, avec les mêmes vues et les mêmes angles, exportés en PDF.")],
  how="Comment ça marche",
  steps=[("Vous demandez votre code", 'Via le <a href="{FORM}">formulaire de demande</a>, avec votre nom, votre établissement et votre formation, si vous êtes étudiant ou enseignant, et votre adresse e-mail institutionnelle (par exemple prenom.nom@universite.fr). Les adresses personnelles (Gmail, Hotmail, Outlook…) ne sont pas acceptées. Les enseignants peuvent partager le formulaire avec leurs étudiants.'),
         ("Le code arrive sur votre e-mail institutionnel", f"C'est un code personnel qui commence par EDU, au format {CODE}, à activer avant le 31 décembre de l'année indiquée dans l'e-mail."),
         ("Vous l'activez sur votre téléphone", "Cela prend moins d'une minute. Voir les étapes ci-dessous.")],
  android='<span class="path">Réglages › Passer à Pro › J\'ai un code universitaire</span>. Saisissez le code et touchez Appliquer. Aucune carte n\'est demandée, et rien n\'est facturé après l\'année.',
  iphone="La version iPhone arrive bientôt sur l'App Store. Les utilisateurs d'iPhone recevront un code App Store, à utiliser dans Réglages › Passer à Pro › Utiliser un code.",
  rules_h="Règles du programme",
  rules=[("Pour qui", "Étudiants et enseignants des formations en kinésithérapie, y compris les cliniques universitaires."), ("Durée", "1 an de Pro à partir de l'activation. Chaque code ne fonctionne qu'une seule fois."),
         ("E-mail", "La demande se fait avec l'adresse e-mail de l'établissement d'enseignement, et le code y est envoyé. Les demandes avec une adresse personnelle ne sont pas acceptées."),
         ("Validité du code", "À activer avant le 31 décembre de l'année du code."),
         ("Utilisation", "Un code par personne, pour votre propre téléphone. Le code est personnel : ne le partagez pas et ne le publiez pas."), ("Coût", "Aucun, ni pour l'établissement ni pour les étudiants et enseignants.")],
  priv_h="La confidentialité en cours",
  priv=["Photos, patients et examens restent sur le téléphone. Aucun compte, et la sauvegarde est facultative (désactivée par défaut).", "Le consentement photo de chaque personne est enregistré et figure sur le rapport.",
        "Les visages sont pixelisés sur les rapports et les images partagées."],
  cta_h="Vous étudiez ou enseignez la kinésithérapie ?", cta="La demande prend une minute. Utilisez l'adresse e-mail de votre établissement ; le code y est envoyé.",
  disclaimer="postural.fit est un outil de documentation et d'enseignement. Ce n'est pas un dispositif médical et il ne diagnostique, ne traite ni ne prévient aucune affection. Les angles sont des estimations fondées sur des repères vérifiés par le praticien.",
  site="Site postural.fit", privacy="Confidentialité",
),
"de": dict(
  title="postural.fit Hochschulen", eyebrow="Hochschulprogramm",
  h1="Ein Jahr <em>Pro</em> für alle, die Physiotherapie studieren oder lehren",
  lede="Alle Studierenden und Lehrenden fordern mit ihrer Hochschul-E-Mail einen eigenen Code an, aktivieren ihn auf dem Smartphone und nutzen postural.fit ein Jahr lang komplett und kostenlos.",
  ask="Meinen Code anfordern", play="Bei Google Play laden", readout_label="Beispiele für in der App gemessene Winkel",
  readout=[("CVA", "48,6°"), ("Schulter R höher", "2,2°"), ("Q-Winkel L", "15,1°"), ("Rückfuß R", "Valgus 13,0°")],
  get="Was Studierende und Lehrende bekommen", free_tag="Schon in der kostenlosen Version",
  free=["30 Haltungswinkel aus Fotos, mit CVA, Q-Winkel und Beckenkippung", "Automatisch gesetzte anatomische Punkte, mit dem Finger anpassbar",
        "Gelenkwinkel aus Fotos: Schulter, Ellenbogen, Hüfte, Knie und Sprunggelenk", "Fersenausrichtung: neutral, Valgus oder Varus",
        "Körperkarte mit Fokusbereichen von 1 bis 10", "Vorher-Nachher-Bild, fertig für Instagram", "PDF-Bericht, bis zu 3 Klienten"],
  pro_tag="Mit dem Code: 1 Jahr Pro",
  pro=["Unbegrenzte Klienten, für den ganzen Kurs und die Praktika", "Vorher und nachher Seite an Seite in allen Vergleichen",
       "Verlaufsdiagramme über 3 bis 6 Untersuchungen", "PDF mit Name und Logo der Hochschulambulanz"],
  class_h="Einsatz im Unterricht",
  uses=[("Übung der Haltungsanalyse", "Studierende fotografieren sich gegenseitig von vorn, von der Seite und von hinten und besprechen die Winkel, die die App berechnet."),
        ("Hochschulambulanz und Praktikum", "Dokumentieren Sie Patienten über das Semester und zeigen Sie den Verlauf mit Vorher-Nachher und Diagrammen."),
        ("Haus- und Abschlussarbeiten", "Standardisierte Aufnahmen mit denselben Ansichten und Winkeln, als PDF exportiert.")],
  how="So funktioniert es",
  steps=[("Sie fordern Ihren Code an", 'Über das <a href="{FORM}">Anfrageformular</a>, mit Name, Hochschule und Studiengang, ob Sie studieren oder lehren, und Ihrer Hochschul-E-Mail (zum Beispiel name@uni-beispiel.de). Private Adressen wie Gmail, Hotmail oder Outlook werden nicht akzeptiert. Lehrende können das Formular an ihren Kurs weitergeben.'),
         ("Der Code kommt an Ihre Hochschul-E-Mail", f"Ein persönlicher Code, der mit EDU beginnt, im Format {CODE}, aktivierbar bis zum 31. Dezember des in der E-Mail angegebenen Jahres."),
         ("Sie aktivieren ihn auf Ihrem Smartphone", "Das dauert keine Minute. Die Schritte stehen unten.")],
  android='<span class="path">Einstellungen › Auf Pro upgraden › Ich habe einen Hochschulcode</span>. Code eingeben und auf Einlösen tippen. Keine Karte nötig, und nach dem Jahr wird nichts berechnet.',
  iphone="Die iPhone-Version kommt bald in den App Store. iPhone-Nutzer erhalten einen App-Store-Code, der unter Einstellungen › Auf Pro upgraden › Code einlösen aktiviert wird.",
  rules_h="Programmregeln",
  rules=[("Für wen", "Studierende und Lehrende der Physiotherapie, auch in Hochschulambulanzen."), ("Dauer", "1 Jahr Pro ab der Aktivierung. Jeder Code funktioniert nur einmal."),
         ("E-Mail", "Die Anfrage erfolgt mit der E-Mail-Adresse der Hochschule, und der Code wird dorthin geschickt. Anfragen mit privater E-Mail werden nicht akzeptiert."),
         ("Gültigkeit", "Aktivierbar bis zum 31. Dezember des Code-Jahres."),
         ("Nutzung", "Ein Code pro Person, für das eigene Smartphone. Der Code ist persönlich: nicht weitergeben oder veröffentlichen."), ("Kosten", "Keine, weder für die Hochschule noch für Studierende und Lehrende.")],
  priv_h="Datenschutz im Unterricht",
  priv=["Fotos, Klienten und Untersuchungen bleiben auf dem Smartphone. Kein Konto, und das Backup ist optional (standardmäßig aus).", "Die Foto-Einwilligung jeder Person wird gespeichert und im Bericht vermerkt.",
        "Gesichter werden in Berichten und geteilten Bildern verpixelt."],
  cta_h="Sie studieren oder lehren Physiotherapie?", cta="Die Anfrage dauert eine Minute. Nutzen Sie Ihre Hochschul-E-Mail; der Code wird dorthin geschickt.",
  disclaimer="postural.fit ist ein Dokumentations- und Lehrwerkzeug. Die App ist kein Medizinprodukt und diagnostiziert, behandelt oder verhindert keine Erkrankung. Die Winkel sind Schätzungen auf Basis der vom Fachpersonal bestätigten Punkte.",
  site="postural.fit-Website", privacy="Datenschutz",
),
"it": dict(
  title="postural.fit Università", eyebrow="Programma universitario",
  h1="Un anno di <em>Pro</em> per chi studia e insegna fisioterapia",
  lede="Ogni studente o docente richiede il proprio codice con l'e-mail dell'ateneo, lo attiva sul telefono e usa postural.fit completo per un anno, senza pagare nulla.",
  ask="Richiedi il mio codice", play="Scarica su Google Play", readout_label="Esempi di angoli misurati nell'app",
  readout=[("CVA", "48,6°"), ("Spalla dx più alta", "2,2°"), ("Angolo Q sx", "15,1°"), ("Retropiede dx", "valgo 13,0°")],
  get="Cosa ricevono studenti e docenti", free_tag="Già nel piano gratuito",
  free=["30 angoli posturali dalle foto, con CVA, angolo Q e inclinazione pelvica", "Punti anatomici posizionati automaticamente, regolabili con il dito",
        "Angoli articolari dalle foto: spalla, gomito, anca, ginocchio e caviglia", "Allineamento del tallone: neutro, valgo o varo",
        "Mappa corporea con punti di attenzione da 1 a 10", "Immagine prima e dopo pronta per Instagram", "Referto PDF, fino a 3 clienti"],
  pro_tag="Con il codice: Pro per 1 anno",
  pro=["Clienti illimitati, per tutta la classe e il tirocinio", "Prima e dopo fianco a fianco in tutti i confronti",
       "Grafici di andamento su 3–6 valutazioni", "PDF con il nome e il logo dell'ambulatorio didattico"],
  class_h="Come usarlo in aula",
  uses=[("Esercitazioni di valutazione posturale", "Gli studenti fotografano i compagni di fronte, di lato e da dietro e discutono gli angoli calcolati dall'app."),
        ("Ambulatorio didattico e tirocinio", "Documenta i pazienti durante il semestre e mostra i progressi con prima e dopo e con i grafici."),
        ("Elaborati e tesi", "Registrazioni standardizzate, con le stesse viste e gli stessi angoli, esportate in PDF.")],
  how="Come funziona",
  steps=[("Richiedi il tuo codice", 'Tramite il <a href="{FORM}">modulo di richiesta</a>, con nome, ateneo e corso, se sei studente o docente, e la tua e-mail istituzionale (per esempio nome.cognome@studenti.universita.it). Gli indirizzi personali come Gmail, Hotmail o Outlook non sono accettati. I docenti possono condividere il modulo con la classe.'),
         ("Il codice arriva alla tua e-mail istituzionale", f"È un codice personale che inizia con EDU, nel formato {CODE}, e si può attivare entro il 31 dicembre dell'anno indicato nell'e-mail."),
         ("Lo attivi sul telefono", "Ci vuole meno di un minuto. Vedi i passaggi qui sotto.")],
  android='<span class="path">Impostazioni › Passa a Pro › Ho un codice universitario</span>. Inserisci il codice e tocca Applica. Non serve una carta e non viene addebitato nulla dopo l\'anno.',
  iphone="La versione per iPhone arriva presto sull'App Store. Chi usa iPhone riceverà un codice App Store, da riscattare in Impostazioni › Passa a Pro › Riscatta codice.",
  rules_h="Regole del programma",
  rules=[("Per chi", "Studenti e docenti dei corsi di fisioterapia, inclusi gli ambulatori didattici."), ("Durata", "1 anno di Pro dall'attivazione. Ogni codice funziona una sola volta."),
         ("E-mail", "La richiesta si fa con l'e-mail dell'istituto, e il codice viene inviato lì. Le richieste con e-mail personale non sono accettate."),
         ("Validità del codice", "Attivabile entro il 31 dicembre dell'anno del codice."),
         ("Uso", "Un codice per persona, per il proprio telefono. Il codice è personale: non condividerlo né pubblicarlo."), ("Costo", "Nessuno, né per l'istituto né per studenti e docenti.")],
  priv_h="Privacy in aula",
  priv=["Foto, clienti e valutazioni restano sul telefono. Nessun account, e il backup è facoltativo (disattivato per impostazione predefinita).", "Il consenso fotografico di ogni persona viene registrato e riportato nel referto.",
        "I volti sono pixelati nei referti e nelle immagini condivise."],
  cta_h="Studi o insegni fisioterapia?", cta="La richiesta richiede un minuto. Usa l'e-mail del tuo ateneo; il codice arriva lì.",
  disclaimer="postural.fit è uno strumento di documentazione e didattica. Non è un dispositivo medico e non diagnostica, tratta né previene alcuna condizione. Gli angoli sono stime basate sui punti confermati dal professionista.",
  site="Sito di postural.fit", privacy="Privacy",
),
"nl": dict(
  title="postural.fit Onderwijs", eyebrow="Onderwijsprogramma",
  h1="Een jaar <em>Pro</em> voor wie fysiotherapie studeert of doceert",
  lede="Elke student of docent vraagt met het e-mailadres van de onderwijsinstelling een eigen code aan, activeert die op de telefoon en gebruikt postural.fit een jaar lang volledig, gratis.",
  ask="Mijn code aanvragen", play="Downloaden op Google Play", readout_label="Voorbeelden van hoeken gemeten in de app",
  readout=[("CVA", "48,6°"), ("Schouder R hoger", "2,2°"), ("Q-hoek L", "15,1°"), ("Achtervoet R", "valgus 13,0°")],
  get="Wat studenten en docenten krijgen", free_tag="Al in de gratis versie",
  free=["30 houdingshoeken uit foto's, met CVA, Q-hoek en bekkenkanteling", "Anatomische punten automatisch geplaatst, met je vinger bij te stellen",
        "Gewrichtshoeken uit foto's: schouder, elleboog, heup, knie en enkel", "Hieluitlijning: neutraal, valgus of varus",
        "Lichaamskaart met aandachtspunten van 1 tot 10", "Voor-en-na-afbeelding klaar voor Instagram", "Pdf-rapport, tot 3 cliënten"],
  pro_tag="Met de code: 1 jaar Pro",
  pro=["Onbeperkt cliënten, voor de hele klas en de stage", "Voor en na naast elkaar in alle vergelijkingen",
       "Verloopgrafieken over 3 tot 6 onderzoeken", "Pdf met de naam en het logo van de onderwijskliniek"],
  class_h="Gebruik in de les",
  uses=[("Oefenen met houdingsonderzoek", "Studenten fotograferen elkaar van voren, opzij en van achteren en bespreken de hoeken die de app berekent."),
        ("Onderwijskliniek en stage", "Documenteer patiënten gedurende het semester en laat het verloop zien met voor en na en met grafieken."),
        ("Opdrachten en scripties", "Gestandaardiseerde vastleggingen, met dezelfde aanzichten en hoeken, als pdf geëxporteerd.")],
  how="Zo werkt het",
  steps=[("Je vraagt je code aan", 'Via het <a href="{FORM}">aanvraagformulier</a>, met je naam, onderwijsinstelling en opleiding, of je student of docent bent, en het e-mailadres van je instelling (bijvoorbeeld naam@student.hogeschool.nl). Persoonlijke adressen zoals Gmail, Hotmail of Outlook worden niet geaccepteerd. Docenten kunnen het formulier met de klas delen.'),
         ("De code komt op het e-mailadres van je instelling", f"Het is een persoonlijke code die begint met EDU, in de vorm {CODE}, en die je tot en met 31 december van het in de e-mail vermelde jaar kunt activeren."),
         ("Je activeert hem op je telefoon", "Dat duurt minder dan een minuut. Zie de stappen hieronder.")],
  android='<span class="path">Instellingen › Upgraden naar Pro › Ik heb een universiteitscode</span>. Voer de code in en tik op Toepassen. Er is geen betaalkaart nodig en na het jaar wordt niets in rekening gebracht.',
  iphone="De iPhone-versie komt binnenkort in de App Store. Wie een iPhone heeft, krijgt een App Store-code, die je inwisselt via Instellingen › Upgraden naar Pro › Code inwisselen.",
  rules_h="Spelregels",
  rules=[("Voor wie", "Studenten en docenten van fysiotherapieopleidingen, ook in onderwijsklinieken."), ("Duur", "1 jaar Pro vanaf de activering. Elke code werkt maar één keer."),
         ("E-mail", "De aanvraag gaat via het e-mailadres van de onderwijsinstelling, en de code wordt daarheen gestuurd. Aanvragen met een persoonlijk adres worden niet geaccepteerd."),
         ("Geldigheid", "Te activeren tot en met 31 december van het jaar van de code."),
         ("Gebruik", "Eén code per persoon, voor je eigen telefoon. De code is persoonlijk: niet delen of publiceren."), ("Kosten", "Geen, voor de instelling noch voor studenten en docenten.")],
  priv_h="Privacy in de les",
  priv=["Foto's, cliënten en onderzoeken blijven op de telefoon. Geen account, en de back-up is optioneel (standaard uit).", "De fototoestemming van elke persoon wordt vastgelegd en op het rapport vermeld.",
        "Gezichten worden gepixeld op rapporten en gedeelde afbeeldingen."],
  cta_h="Studeer of doceer je fysiotherapie?", cta="Aanvragen kost een minuut. Gebruik het e-mailadres van je instelling; daar komt de code.",
  disclaimer="postural.fit is een hulpmiddel voor documentatie en onderwijs. Het is geen medisch hulpmiddel en stelt geen diagnose, behandelt of voorkomt geen aandoening. Hoeken zijn schattingen op basis van punten die door de professional zijn gecontroleerd.",
  site="Website van postural.fit", privacy="Privacy",
),
"pl": dict(
  title="postural.fit Uczelnie", eyebrow="Program dla uczelni",
  h1="Rok <em>Pro</em> dla studentów i wykładowców fizjoterapii",
  lede="Każdy student lub wykładowca zamawia własny kod z adresu e-mail uczelni, aktywuje go w telefonie i przez rok korzysta z pełnego postural.fit za darmo.",
  ask="Poproś o kod", play="Pobierz z Google Play", readout_label="Przykłady kątów mierzonych w aplikacji",
  readout=[("CVA", "48,6°"), ("Prawy bark wyżej", "2,2°"), ("Kąt Q lewy", "15,1°"), ("Tyłostopie prawe", "koślawe 13,0°")],
  get="Co otrzymują studenci i wykładowcy", free_tag="Już w wersji darmowej",
  free=["30 kątów postawy ze zdjęć, w tym CVA, kąt Q i pochylenie miednicy", "Punkty anatomiczne rozmieszczane automatycznie, do poprawienia palcem",
        "Kąty stawowe ze zdjęć: bark, łokieć, biodro, kolano i staw skokowy", "Ustawienie pięty: neutralne, koślawe lub szpotawe",
        "Mapa ciała z obszarami uwagi od 1 do 10", "Obraz przed i po gotowy na Instagram", "Raport PDF, do 3 klientów"],
  pro_tag="Z kodem: Pro na 1 rok",
  pro=["Nielimitowani klienci, dla całej grupy i na praktyki", "Przed i po obok siebie we wszystkich porównaniach",
       "Wykresy trendu z 3 do 6 badań", "PDF z nazwą i logo przychodni uczelnianej"],
  class_h="Jak używać na zajęciach",
  uses=[("Ćwiczenia z oceny postawy", "Studenci fotografują się nawzajem z przodu, z boku i z tyłu i omawiają kąty obliczone przez aplikację."),
        ("Przychodnia uczelniana i praktyki", "Dokumentuj pacjentów przez cały semestr i pokazuj postępy dzięki porównaniu przed i po oraz wykresom."),
        ("Prace zaliczeniowe i dyplomowe", "Ustandaryzowana dokumentacja, z tymi samymi widokami i kątami, eksportowana do PDF.")],
  how="Jak to działa",
  steps=[("Zamawiasz swój kod", 'Przez <a href="{FORM}">formularz zgłoszeniowy</a>: podaj imię i nazwisko, uczelnię i kierunek, czy jesteś studentem czy wykładowcą, oraz uczelniany adres e-mail (na przykład imie.nazwisko@uczelnia.edu.pl). Adresy prywatne, takie jak Gmail, Hotmail czy Outlook, nie są akceptowane. Wykładowcy mogą udostępnić formularz swojej grupie.'),
         ("Kod przychodzi na uczelniany e-mail", f"To osobisty kod zaczynający się od EDU, w formacie {CODE}, który można aktywować do 31 grudnia roku podanego w e-mailu."),
         ("Aktywujesz go w telefonie", "Zajmuje to mniej niż minutę. Kroki znajdziesz poniżej.")],
  android='<span class="path">Ustawienia › Przejdź na Pro › Mam kod uczelniany</span>. Wpisz kod i dotknij Zastosuj. Nie trzeba podawać karty, a po roku nic nie jest pobierane.',
  iphone="Wersja na iPhone'a wkrótce pojawi się w App Store. Użytkownicy iPhone'a otrzymają kod App Store, który aktywuje się w Ustawienia › Przejdź na Pro › Zrealizuj kod.",
  rules_h="Zasady programu",
  rules=[("Dla kogo", "Studenci i wykładowcy kierunków fizjoterapii, także w przychodniach uczelnianych."), ("Czas trwania", "1 rok Pro od aktywacji. Każdy kod działa tylko raz."),
         ("E-mail", "Zgłoszenie składa się z adresu e-mail uczelni i na ten adres wysyłany jest kod. Zgłoszenia z prywatnych adresów nie są akceptowane."),
         ("Ważność kodu", "Można go aktywować do 31 grudnia roku kodu."),
         ("Korzystanie", "Jeden kod na osobę, na własny telefon. Kod jest osobisty: nie udostępniaj go i nie publikuj."), ("Koszt", "Żaden, ani dla uczelni, ani dla studentów i wykładowców.")],
  priv_h="Prywatność na zajęciach",
  priv=["Zdjęcia, klienci i badania zostają w telefonie. Bez konta, a kopia zapasowa jest opcjonalna (domyślnie wyłączona).", "Zgoda każdej osoby na zdjęcia jest zapisywana i widoczna w raporcie.",
        "Twarze są rozmywane w raportach i udostępnianych obrazach."],
  cta_h="Studiujesz lub uczysz fizjoterapii?", cta="Zgłoszenie zajmuje minutę. Użyj adresu e-mail swojej uczelni; kod przyjdzie na ten adres.",
  disclaimer="postural.fit to narzędzie do dokumentacji i nauczania. Nie jest wyrobem medycznym i nie służy do diagnozowania, leczenia ani zapobiegania żadnym schorzeniom. Kąty są wartościami szacunkowymi opartymi na punktach zatwierdzonych przez specjalistę.",
  site="Strona postural.fit", privacy="Prywatność",
),
}


def page(l):
    t = T[l]
    up = "../" * PATH[l].count("/")
    style = (ROOT / "_uni_style.html").read_text()
    logo = (ROOT / "_uni_logo.txt").read_text().strip()
    lang_attr = "pt-BR" if l == "pt" else l
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{PATH[k]}">' for k in ORDER)
    readout = "".join(f"<span>{a} <i>{b}</i></span>" for a, b in t["readout"])
    li = lambda xs, ind="          ": "\n".join(f"{ind}<li>{x}</li>" for x in xs)
    uses = "\n".join(f'      <div><h3>{h}</h3><p class="muted">{p}</p></div>' for h, p in t["uses"])
    steps = "\n".join(f'      <li><div><h3>{h}</h3><p class="muted">{p.replace("{FORM}", FORM)}</p></div></li>' for h, p in t["steps"])
    rules = "\n".join(f"      <dt>{a}</dt><dd>{b}</dd>" for a, b in t["rules"])
    langs = " · ".join(f'<a href="{up}{PATH[k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == l else "") + f">{NAMES[k]}</a>" for k in ORDER)
    extra = f' · <a href="{up}{GUIDE[l]}">{GUIDE_LABEL[l]}</a>'
    play = f"{PLAY}&amp;hl={l}"
    return f"""<!doctype html>
<html lang="{lang_attr}">
<head>
<meta charset="utf-8">
{_lang.redirect({k: up + PATH[k] for k in ORDER if k != "en"}) if l == "en" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["lede"]}">
<link rel="canonical" href="{SITE}{PATH[l]}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{PATH["en"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["lede"]}">
<meta property="og:image" content="{SITE}shots/{l}/01.jpg">
<link rel="icon" href="{up}icon.png">
{style}
<header class="hero">
  <div class="wrap">
    <div class="brand"><img src="{logo}" alt=""><span>postural<b>.</b>fit</span></div>
    <div class="eyebrow">{t["eyebrow"]}</div>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="actions">
      <a class="btn primary" href="{FORM}">{t["ask"]}</a>
      <a class="btn ghost" href="{play}">{t["play"]}</a>
    </div>
    <div class="readout" aria-label="{t["readout_label"]}">
      {readout}
    </div>
  </div>
</header>

<main class="wrap">
  <section>
    <h2>{t["get"]}</h2>
    <div class="plans">
      <div class="plan">
        <span class="tag">{t["free_tag"]}</span>
        <ul class="ticks">
{li(t["free"])}
        </ul>
      </div>
      <div class="plan pro">
        <span class="tag">{t["pro_tag"]}</span>
        <ul class="ticks">
{li(t["pro"])}
        </ul>
      </div>
    </div>
  </section>

  <section>
    <h2>{t["class_h"]}</h2>
    <div class="uses">
{uses}
    </div>
  </section>

  <section>
    <h2>{t["how"]}</h2>
    <ol class="steps">
{steps}
    </ol>
    <div class="platforms">
      <div class="platform">
        <h3>Android</h3>
        <p class="muted">{t["android"]}</p>
      </div>
      <div class="platform">
        <h3>iPhone</h3>
        <p class="muted">{t["iphone"]}</p>
      </div>
    </div>
  </section>

  <section>
    <h2>{t["rules_h"]}</h2>
    <dl class="rules">
{rules}
    </dl>
  </section>

  <section>
    <h2>{t["priv_h"]}</h2>
    <ul class="ticks">
{li(t["priv"], "      ")}
    </ul>
  </section>

  <section class="cta">
    <h2>{t["cta_h"]}</h2>
    <p>{t["cta"]}</p>
    <div class="actions"><a class="btn primary" href="{FORM}">{t["ask"]}</a></div>
  </section>
</main>

<footer>
  <div class="wrap">
    <p>{t["disclaimer"]}</p>
    <p><a href="{up}{HOME[l]}">{t["site"]}</a>{extra} · <a href="{up}{_build_legal.PRIV[l]}">{t["privacy"]}</a></p>
    <p>{langs}</p>
    <p>{_lang.social(l, " · ")}</p>
  </div>
</footer>
{_lang.REMEMBER}
</html>
"""


def build():
    for l in ORDER:
        out = ROOT / PATH[l] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(l))
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build()
