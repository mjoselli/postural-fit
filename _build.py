#!/usr/bin/env python3
"""Writes the home page in every app language: index.html (English) and <lang>/index.html.
Edit the texts here, then run `python3 _build.py`. Jekyll skips files starting with _, so this isn't published."""
import json
import _build_uni
import _lang
import _build_legal
import _build_angles
import _build_guide
from _build_uni import PATH as UNI_PATH
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://mjoselli.github.io/postural-fit/"
PLAY = "https://play.google.com/store/apps/details?id=fit.postural.app"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfmbp_o1miTPe2YIzMLSmimPviVpAwgsGnd5zM7FXJ9nbbreQ/viewform"
ORDER = ["en", "pt", "es", "fr", "de", "it", "nl", "pl"]
NAMES = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "de": "Deutsch", "it": "Italiano",
         "nl": "Nederlands", "pl": "Polski"}
LOCALE = {"en": "en_US", "pt": "pt_BR", "es": "es_ES", "fr": "fr_FR", "de": "de_DE", "it": "it_IT", "nl": "nl_NL", "pl": "pl_PL"}
# Promo videos (posture repo: Apps/PostureAndroid/Tools/promo_video.py), unlisted on YouTube.
VIDEO = {"en": "-fi3CpMwJas", "pt": "ZFJ-gGMPbUQ", "es": "qhbN7wbJUIA", "fr": "4_8-dGXYOJc", "de": "qfqzD1WVIk8",
         "it": "b61zCeB5ZTY", "nl": "-34itIZD3X0", "pl": "nalYh2G_jvk"}
ICONS = ["📸", "📍", "📐", "🦴", "🦶", "🗺️", "↔️", "📄", "✍️", "🖼️", "📝", "👥", "🧭"]
GALLERY = ["01", "02", "03", "05", "06", "08"]  # points, angles, heel, before/after, report, privacy

T = {
"en": dict(
  title="postural.fit · Posture photos, angles and PDF reports",
  desc="Document posture with photos and follow it across sessions. Points placed for you, 30 photo angles, before and after, and PDF reports. For physical therapists, chiropractors, trainers and Pilates instructors. Data stays on your device; backup is optional.",
  og="Points placed for you, 30 photo angles, before and after, and PDF reports. Free on Android.",
  nav=("Features", "Pricing", "Privacy"),
  h1="Posture photos in <em>seconds</em>",
  lead="Photograph your client, check the points placed for you, and get photo angles, before and after, and a PDF report you can share. On Android; iPhone and iPad coming soon.",
  cta="Get it free on Google Play",
  phone_alt="postural.fit placing points on a side-view posture photo",
  flow_h2='From photo to report in <span class="accent">minutes</span>',
  flow_sub="Capture, check the points, read the angles, share. Swipe through the app.",
  alts=["Posture photos in seconds: points placed automatically on every photo", "30 angles, highlighted for you: head, shoulders, spine, pelvis and knees",
        "Heel alignment: rearfoot angle of each foot", "Before and after, side by side", "Branded PDF reports with your clinic's name and logo",
        "Private by design: signed photo consent, no account, optional backup"],
  video="See it in 30 seconds",
  video_title="postural.fit promo video",
  feat_h2="Everything you need to document posture",
  feat_sub="Built for physical therapists, chiropractors, personal trainers and Pilates instructors.",
  cards=[
    ("Guided capture", "Quick (side only), 2-view, 3-view or 4-view exams. The shutter waits until the phone is level, and every photo is saved as soon as it's taken. Import from your gallery too."),
    ("Automatic landmarks", "Points are placed on every photo for you, and you drag them into place. Back view with spine levels from C7 to L3."),
    ("30 photo angles", "Head, shoulders, trunk, spine, pelvis and knees, including the craniovertebral angle, Q-angle and pelvic tilt. Values above limits you set are highlighted."),
    ("Joint angles from photos", "Shoulder, elbow, wrist, hip, knee, ankle, neck and trunk. The app finds the joint for you, and each movement shows its normal range for reference."),
    ("Heel alignment", "A close-up of the lower legs from behind, barefoot or on insoles. The rearfoot angle of each foot, read as neutral, valgus or varus."),
    ("Focus areas", "Mark focus areas on a front and back body figure, with a level from 1 to 10."),
    ("Before and after", "Compare two exams side by side, follow 3 to 6 exams on charts (Pro), and share a before-and-after image for Instagram with faces pixelated."),
    ("PDF reports", "Annotated photos and angle tables in one tap, in any of the 8 languages. Your clinic's name and logo with Pro."),
    ("Photo consent", "Clients sign photo consent on screen, and it's noted on every report. Faces are pixelated on reports by default."),
    ("Clean images", "Backgrounds are removed by default, so only the person shows on reports and shared images. Share the annotated photos as JPGs for notes or presentations."),
    ("Your notes, your language", "Add notes to any report. The report can use a different language from the app, and heights and weights can be metric or imperial."),
    ("Clients in one place", "Each client keeps their exams, reports and progress together, with search. Unfinished exams continue where they stopped, and a Quick exam needs no client at all."),
    ("Guides on every screen", "Short guides explain each screen the first time, and the capture checklist covers distance, camera height, clothing and light."),
  ],
  priv_h2='Private by <span class="hl">design</span>',
  priv_p="Clients, photos and exams stay on your device. No account, no tracking. Backup is optional and off by default. Landmark detection runs on the device.",
  pills=["No account", "Optional backup", "No analytics", "On-device detection", "Face blur"],
  priv_link="Read the privacy policy →",
  price_h2="Start free. Go Pro when you grow.",
  price_sub="Every exam type, joint angles, focus areas, custom limits and reports are free. Pro removes the limits and adds your brand.",
  free=("Free", "$0", ["Up to 3 clients", "Every exam type, photo angles and joint angles", "Custom limits", "PDF reports", "One comparison per client"]),
  pro=('US$2.99 <small>/ month</small>', "or US$19.99 / year, with a 14-day free trial",
       ["Unlimited clients", "Unlimited comparisons", "Trend of 3–6 exams with charts", "Your clinic's name and logo on reports"]),
  price_note="Prices in USD; local prices vary by country. Auto-renewing subscription, cancel anytime in Google Play.",
  gift=("A month of Pro for your feedback", 'Tell us what\'s missing in Settings → "What\'s missing in the app?". Any answer, good or bad, turns on Pro for a month.'),
  uni=("A year of Pro for universities", "Physical therapy students and teachers get a free year of Pro with a personal code. Request it with your institution's email address; personal addresses (Gmail, Hotmail, Outlook…) aren't accepted.", "Request your code", "How the programme works"),
  disclaimer="Angles are estimates based on points the professional checks. postural.fit is a documentation and education tool. It is not a medical device and does not diagnose, treat or prevent any condition. Always seek a doctor's advice in addition to using this app and before making any medical decisions.",
  foot=("Privacy", "Terms of Use", "Support"),
),
"pt": dict(
  title="postural.fit · Fotos de postura, ângulos e relatórios em PDF",
  desc="Documente a postura com fotos e acompanhe a evolução entre as sessões. Pontos marcados para você, 30 ângulos nas fotos, antes e depois e relatórios em PDF. Para fisioterapeutas, quiropraxistas, personal trainers e instrutores de Pilates. Os dados ficam no seu aparelho; o backup é opcional.",
  og="Pontos marcados para você, 30 ângulos nas fotos, antes e depois e relatórios em PDF. Grátis no Android.",
  nav=("Recursos", "Preços", "Privacidade"),
  h1="Fotos de postura em <em>segundos</em>",
  lead="Fotografe o cliente, confira os pontos marcados para você e tenha ângulos nas fotos, antes e depois e um relatório em PDF para compartilhar. No Android; iPhone e iPad em breve.",
  cta="Baixe grátis no Google Play",
  phone_alt="postural.fit marcando pontos numa foto de postura de perfil",
  flow_h2='Da foto ao relatório em <span class="accent">minutos</span>',
  flow_sub="Fotografe, confira os pontos, leia os ângulos, compartilhe. Deslize para ver o app.",
  video="Veja o app em 30 segundos",
  video_title="Vídeo de apresentação do postural.fit",
  feat_h2="Tudo para documentar a postura",
  feat_sub="Feito para fisioterapeutas, quiropraxistas, personal trainers e instrutores de Pilates.",
  cards=[
    ("Captura guiada", "Exames rápido (só lateral), de 2, 3 ou 4 vistas. O disparo espera o celular ficar nivelado, e cada foto é salva na hora. Também dá para importar da galeria."),
    ("Pontos automáticos", "Os pontos aparecem marcados em cada foto, e você arrasta para ajustar. Vista posterior com a coluna de C7 a L3."),
    ("30 ângulos nas fotos", "Cabeça, ombros, tronco, coluna, pelve e joelhos, incluindo o ângulo craniovertebral, o ângulo Q e a inclinação pélvica. Valores acima dos limites que você define ficam destacados."),
    ("Ângulos articulares nas fotos", "Ombro, cotovelo, punho, quadril, joelho, tornozelo, pescoço e tronco. O app encontra a articulação, e cada movimento mostra a amplitude normal como referência."),
    ("Alinhamento do calcanhar", "Uma foto de perto das pernas por trás, descalço ou sobre a palmilha. O ângulo do retropé de cada pé, lido como neutro, valgo ou varo."),
    ("Pontos de atenção", "Marque pontos de atenção numa figura do corpo de frente e de costas, com um nível de 1 a 10."),
    ("Antes e depois", "Compare dois exames lado a lado, acompanhe de 3 a 6 exames em gráficos (Pro) e compartilhe uma imagem de antes e depois para o Instagram, com o rosto pixelado."),
    ("Relatórios em PDF", "Fotos anotadas e tabelas de ângulos com um toque, em qualquer um dos 8 idiomas. O nome e o logo da sua clínica com o Pro."),
    ("Consentimento de imagem", "O cliente assina o consentimento na tela, e ele aparece em cada relatório. Os rostos saem pixelados nos relatórios por padrão."),
    ("Imagens limpas", "O fundo é removido por padrão, e só a pessoa aparece no relatório e nas imagens compartilhadas. Envie as fotos anotadas em JPG para anotações ou aulas."),
    ("Suas observações, no seu idioma", "Inclua observações em qualquer relatório. O relatório pode sair num idioma diferente do app, e altura e peso em unidades métricas ou imperiais."),
    ("Clientes organizados", "Cada cliente reúne exames, relatórios e evolução, com busca. Exames incompletos continuam de onde pararam, e o exame Rápido nem precisa de cliente."),
    ("Guias em cada tela", "Guias curtos explicam cada tela na primeira vez, e o checklist de captura cobre distância, altura da câmera, roupa e luz."),
  ],
  priv_h2='Privacidade <span class="hl">de verdade</span>',
  priv_p="Clientes, fotos e exames ficam no seu aparelho. Sem conta, sem rastreamento. O backup é opcional e vem desligado. A detecção dos pontos roda no aparelho.",
  pills=["Sem conta", "Backup opcional", "Sem analytics", "Detecção no aparelho", "Rosto pixelado"],
  priv_link="Leia a política de privacidade →",
  price_h2="Comece grátis. Vá de Pro quando crescer.",
  price_sub="Todos os tipos de exame, ângulos articulares, pontos de atenção, limites personalizados e relatórios são grátis. O Pro tira os limites e coloca a sua marca.",
  free=("Grátis", "R$ 0", ["Até 3 clientes", "Todos os tipos de exame, ângulos nas fotos e ângulos articulares", "Limites personalizados", "Relatórios em PDF", "Uma comparação por cliente"]),
  pro=('R$ 14,90 <small>/ mês</small>', "ou R$ 99,90 / ano, com 14 dias grátis",
       ["Clientes ilimitados", "Comparações ilimitadas", "Evolução de 3 a 6 exames em gráficos", "O nome e o logo da sua clínica nos relatórios"]),
  price_note="Preços no Brasil; em outros países o preço é local. Assinatura com renovação automática, cancele quando quiser no Google Play.",
  gift=("1 mês de Pro pela sua opinião", 'Conte o que falta em Ajustes → "O que falta no app?". Qualquer resposta, boa ou ruim, ativa o Pro por um mês.'),
  uni=("1 ano de Pro para universidades", "Alunos e professores de fisioterapia ganham um ano de Pro com um código pessoal. Peça com o e-mail da sua instituição; e-mails pessoais (Gmail, Hotmail, Outlook…) não são aceitos.", "Peça o seu código", "Como funciona o programa"),
  foot=("Privacidade", "Termos de uso", "Suporte"),
),
"es": dict(
  title="postural.fit · Fotos posturales, ángulos e informes PDF",
  desc="Documenta la postura con fotos y sigue su evolución entre sesiones. Puntos marcados automáticamente, 30 ángulos en fotos, antes y después e informes PDF. Para fisioterapeutas, quiroprácticos, entrenadores personales e instructores de Pilates. Los datos se quedan en tu dispositivo; la copia de seguridad es opcional.",
  og="Puntos marcados automáticamente, 30 ángulos en fotos, antes y después e informes PDF. Gratis en Android.",
  nav=("Funciones", "Precios", "Privacidad"),
  h1="Fotos posturales en <em>segundos</em>",
  lead="Fotografía a tu paciente, revisa los puntos que la app marca por ti y obtén ángulos en fotos, antes y después y un informe PDF para compartir. En Android; iPhone y iPad muy pronto.",
  cta="Descárgala gratis en Google Play",
  phone_alt="postural.fit marcando puntos en una foto postural de perfil",
  flow_h2='De la foto al informe en <span class="accent">minutos</span>',
  flow_sub="Captura, revisa los puntos, lee los ángulos, comparte. Desliza para ver la app.",
  video="Conoce la app en 30 segundos",
  video_title="Video de presentación de postural.fit",
  feat_h2="Todo lo que necesitas para documentar la postura",
  feat_sub="Pensado para fisioterapeutas, quiroprácticos, entrenadores personales e instructores de Pilates.",
  cards=[
    ("Captura guiada", "Evaluaciones rápida (solo lateral), de 2, 3 o 4 vistas. El disparador espera a que el teléfono esté nivelado, y cada foto se guarda al momento. También puedes importar de la galería."),
    ("Puntos automáticos", "Los puntos se marcan en cada foto por ti, y tú los arrastras a su lugar. Vista posterior con niveles de la columna de C7 a L3."),
    ("30 ángulos en fotos", "Cabeza, hombros, tronco, columna, pelvis y rodillas, incluido el ángulo craneovertebral, el ángulo Q y la inclinación pélvica. Los valores por encima de los límites que defines se resaltan."),
    ("Ángulos articulares con fotos", "Hombro, codo, muñeca, cadera, rodilla, tobillo, cuello y tronco. La app encuentra la articulación, y cada movimiento muestra su rango normal como referencia."),
    ("Alineación del talón", "Una foto de cerca de las piernas por detrás, descalzo o sobre las plantillas. El ángulo del retropié de cada pie, como neutro, valgo o varo."),
    ("Puntos de atención", "Marca puntos de atención en una figura del cuerpo de frente y de espalda, con un nivel del 1 al 10."),
    ("Antes y después", "Compara dos evaluaciones lado a lado, sigue de 3 a 6 evaluaciones en gráficas (Pro) y comparte una imagen de antes y después para Instagram con los rostros pixelados."),
    ("Informes PDF", "Fotos anotadas y tablas de ángulos con un toque, en cualquiera de los 8 idiomas. Con Pro, el nombre y el logo de tu clínica."),
    ("Consentimiento de imagen", "El paciente firma el consentimiento en la pantalla, y queda indicado en cada informe. Los rostros se pixelan en los informes de forma predeterminada."),
    ("Imágenes limpias", "El fondo se quita de forma predeterminada, así que solo la persona aparece en los informes y en las imágenes compartidas. Comparte las fotos anotadas en JPG para notas o presentaciones."),
    ("Tus notas, en tu idioma", "Agrega notas a cualquier informe. El informe puede estar en un idioma distinto al de la app, y la altura y el peso en unidades métricas o imperiales."),
    ("Pacientes en un solo lugar", "Cada paciente reúne sus evaluaciones, informes y evolución, con búsqueda. Las evaluaciones sin terminar siguen donde quedaron, y la evaluación rápida ni siquiera necesita paciente."),
    ("Guías en cada pantalla", "Guías breves explican cada pantalla la primera vez, y la lista de captura cubre distancia, altura de la cámara, ropa y luz."),
  ],
  priv_h2='Privacidad <span class="hl">de verdad</span>',
  priv_p="Pacientes, fotos y evaluaciones se quedan en tu dispositivo. Sin cuenta, sin rastreo. La copia de seguridad es opcional y viene desactivada. La detección de puntos se hace en el dispositivo.",
  pills=["Sin cuenta", "Copia de seguridad opcional", "Sin analíticas", "Detección en el dispositivo", "Rostros pixelados"],
  priv_link="Lee la política de privacidad →",
  price_h2="Empieza gratis. Pásate a Pro cuando crezcas.",
  price_sub="Todos los tipos de evaluación, ángulos articulares, puntos de atención, límites personalizados e informes son gratis. Pro quita los límites y agrega tu marca.",
  free=("Gratis", "US$0", ["Hasta 3 pacientes", "Todos los tipos de evaluación, ángulos en fotos y ángulos articulares", "Límites personalizados", "Informes PDF", "Una comparación por paciente"]),
  pro=('US$2.99 <small>/ mes</small>', "o US$19.99 / año, con 14 días gratis",
       ["Pacientes ilimitados", "Comparaciones ilimitadas", "Evolución de 3 a 6 evaluaciones en gráficas", "El nombre y el logo de tu clínica en los informes"]),
  price_note="Precios en USD; el precio local varía según el país. Suscripción con renovación automática, cancela cuando quieras en Google Play.",
  gift=("1 mes de Pro por tu opinión", 'Cuéntanos qué falta en Ajustes → "¿Qué le falta a la app?". Cualquier respuesta, buena o mala, activa Pro durante un mes.'),
  uni=("1 año de Pro para universidades", "Estudiantes y profesores de fisioterapia obtienen un año de Pro con un código personal. Pídelo con el correo de tu institución; no se aceptan correos personales (Gmail, Hotmail, Outlook…).", "Pide tu código", "Cómo funciona el programa"),
  foot=("Privacidad", "Términos de uso", "Soporte"),
),
"fr": dict(
  title="postural.fit · Photos de posture, angles et rapports PDF",
  desc="Documentez la posture à partir de photos et suivez son évolution d'une séance à l'autre. Repères placés pour vous, 30 angles sur photo, avant/après et rapports PDF. Pour les kinésithérapeutes, ostéopathes, chiropracteurs, coachs sportifs et instructeurs de Pilates. Les données restent sur votre appareil ; la sauvegarde est facultative.",
  og="Repères placés pour vous, 30 angles sur photo, avant/après et rapports PDF. Gratuit sur Android.",
  nav=("Fonctions", "Tarifs", "Confidentialité"),
  h1="Photos de posture en <em>secondes</em>",
  lead="Photographiez votre patient, vérifiez les repères placés pour vous et obtenez des angles sur photo, un avant/après et un rapport PDF à partager. Sur Android ; iPhone et iPad bientôt.",
  cta="Téléchargez-la gratuitement sur Google Play",
  phone_alt="postural.fit place des repères sur une photo de posture de profil",
  flow_h2='De la photo au rapport en <span class="accent">quelques minutes</span>',
  flow_sub="Photographiez, vérifiez les repères, lisez les angles, partagez. Faites défiler pour voir l'appli.",
  video="L'appli en 30 secondes",
  video_title="Vidéo de présentation de postural.fit",
  feat_h2="Tout pour documenter la posture",
  feat_sub="Conçue pour les kinésithérapeutes, ostéopathes, chiropracteurs, coachs sportifs et instructeurs de Pilates.",
  cards=[
    ("Capture guidée", "Examens rapide (côté seulement), à 2, 3 ou 4 vues. Le déclencheur attend que l'appareil soit de niveau, et chaque photo est enregistrée aussitôt prise. Import depuis la galerie possible."),
    ("Repères automatiques", "Les repères sont placés sur chaque photo pour vous, et vous les faites glisser à leur place. Vue de dos avec les niveaux de la colonne, de C7 à L3."),
    ("30 angles sur photo", "Tête, épaules, tronc, colonne, bassin et genoux, dont l'angle craniovertébral, l'angle Q et la bascule du bassin. Les valeurs au-delà des limites que vous fixez sont mises en évidence."),
    ("Angles articulaires sur photo", "Épaule, coude, poignet, hanche, genou, cheville, cou et tronc. L'appli trouve l'articulation, et chaque mouvement affiche son amplitude normale pour référence."),
    ("Alignement du talon", "Une photo rapprochée des jambes de dos, pieds nus ou sur les semelles. L'angle de l'arrière-pied de chaque pied, lu comme neutre, valgus ou varus."),
    ("Points d'attention", "Marquez des points d'attention sur une silhouette de face et de dos, avec un niveau de 1 à 10."),
    ("Avant et après", "Comparez deux examens côte à côte, suivez 3 à 6 examens sur des graphiques (Pro) et partagez une image avant/après pour Instagram, visages pixelisés."),
    ("Rapports PDF", "Photos annotées et tableaux d'angles en un toucher, dans l'une des 8 langues. Avec Pro, le nom et le logo de votre cabinet."),
    ("Consentement photo", "Le patient signe le consentement photo à l'écran, et il est noté sur chaque rapport. Les visages sont pixelisés par défaut dans les rapports."),
    ("Images épurées", "L'arrière-plan est retiré par défaut : seule la personne apparaît sur les rapports et les images partagées. Partagez les photos annotées en JPG pour vos notes ou présentations."),
    ("Vos notes, dans votre langue", "Ajoutez des notes à chaque rapport. Le rapport peut être dans une autre langue que l'appli, et la taille et le poids en unités métriques ou impériales."),
    ("Patients au même endroit", "Chaque patient regroupe ses examens, rapports et progrès, avec recherche. Un examen inachevé reprend là où il s'est arrêté, et l'examen rapide n'a même pas besoin de patient."),
    ("Guides à chaque écran", "De courts guides expliquent chaque écran la première fois, et la liste de prise de vue couvre la distance, la hauteur de l'appareil, la tenue et la lumière."),
  ],
  priv_h2='La confidentialité, <span class="hl">par défaut</span>',
  priv_p="Patients, photos et examens restent sur votre appareil. Aucun compte, aucun suivi. La sauvegarde est facultative et désactivée par défaut. La détection des repères se fait sur l'appareil.",
  pills=["Aucun compte", "Sauvegarde facultative", "Aucune mesure d'audience", "Détection sur l'appareil", "Visages pixelisés"],
  priv_link="Lire la politique de confidentialité →",
  price_h2="Commencez gratuitement. Passez à Pro en grandissant.",
  price_sub="Tous les types d'examen, angles articulaires, points d'attention, limites personnalisées et rapports sont gratuits. Pro lève les limites et ajoute votre identité.",
  free=("Gratuit", "0 US$", ["Jusqu'à 3 patients", "Tous les types d'examen, angles sur photo et angles articulaires", "Limites personnalisées", "Rapports PDF", "Une comparaison par patient"]),
  pro=('2,99 US$ <small>/ mois</small>', "ou 19,99 US$ / an, avec 14 jours d'essai gratuit",
       ["Patients illimités", "Comparaisons illimitées", "Tendance de 3 à 6 examens en graphiques", "Le nom et le logo de votre cabinet sur les rapports"]),
  price_note="Prix en USD ; les prix locaux varient selon le pays. Abonnement à renouvellement automatique, résiliable à tout moment dans Google Play.",
  gift=("1 mois de Pro contre votre avis", "Dites-nous ce qui manque dans Réglages → « Que manque-t-il à l'appli ? ». Toute réponse, positive ou négative, active Pro pendant un mois."),
  uni=("1 an de Pro pour les universités", "Les étudiants et enseignants en kinésithérapie obtiennent un an de Pro avec un code personnel. Faites la demande avec l'adresse e-mail de votre établissement ; les adresses personnelles (Gmail, Hotmail, Outlook…) ne sont pas acceptées.", "Demandez votre code", "Fonctionnement du programme"),
  foot=("Confidentialité", "Conditions d'utilisation", "Assistance"),
),
"de": dict(
  title="postural.fit · Haltungsfotos, Winkel und PDF-Berichte",
  desc="Körperhaltung mit Fotos dokumentieren und über mehrere Sitzungen verfolgen. Automatisch gesetzte Punkte, 30 Fotowinkel, Vorher/Nachher und PDF-Berichte. Für Physiotherapeuten, Osteopathen, Chiropraktiker, Personal Trainer und Pilates-Trainer. Die Daten bleiben auf Ihrem Gerät; das Backup ist optional.",
  og="Automatisch gesetzte Punkte, 30 Fotowinkel, Vorher/Nachher und PDF-Berichte. Kostenlos für Android.",
  nav=("Funktionen", "Preise", "Datenschutz"),
  h1="Haltungsfotos in <em>Sekunden</em>",
  lead="Fotografieren Sie Ihre Klienten, prüfen Sie die automatisch gesetzten Punkte und erhalten Sie Fotowinkel, Vorher/Nachher und einen PDF-Bericht zum Teilen. Für Android; iPhone und iPad folgen bald.",
  cta="Kostenlos bei Google Play",
  phone_alt="postural.fit setzt Punkte auf einem seitlichen Haltungsfoto",
  flow_h2='Vom Foto zum Bericht in <span class="accent">Minuten</span>',
  flow_sub="Aufnehmen, Punkte prüfen, Winkel ablesen, teilen. Wischen Sie durch die App.",
  video="Die App in 30 Sekunden",
  video_title="Vorstellungsvideo von postural.fit",
  feat_h2="Alles, was Sie zur Haltungsdokumentation brauchen",
  feat_sub="Entwickelt für Physiotherapeuten, Osteopathen, Chiropraktiker, Personal Trainer und Pilates-Trainer.",
  cards=[
    ("Geführte Aufnahme", "Schnelltest (nur Seitenansicht) oder Untersuchungen mit 2, 3 oder 4 Ansichten. Der Auslöser wartet, bis das Gerät im Lot ist, und jedes Foto wird sofort gespeichert. Import aus der Galerie ist auch möglich."),
    ("Automatische Körperpunkte", "Die Punkte werden auf jedem Foto automatisch gesetzt, und Sie ziehen sie an die richtige Stelle. Rückansicht mit Wirbelsäulenhöhen von C7 bis L3."),
    ("30 Fotowinkel", "Kopf, Schultern, Rumpf, Wirbelsäule, Becken und Knie, einschließlich kraniovertebralem Winkel, Q-Winkel und Beckenkippung. Werte jenseits Ihrer eigenen Grenzwerte werden hervorgehoben."),
    ("Gelenkwinkel aus Fotos", "Schulter, Ellenbogen, Handgelenk, Hüfte, Knie, Sprunggelenk, Halswirbelsäule und Rumpf. Die App findet das Gelenk, und jede Bewegung zeigt ihren Normbereich als Referenz."),
    ("Fersenausrichtung", "Eine Nahaufnahme der Unterschenkel von hinten, barfuß oder auf den Einlagen. Der Rückfußwinkel jedes Fußes, als neutral, Valgus oder Varus."),
    ("Fokusbereiche", "Markieren Sie Fokusbereiche auf einer Körperfigur von vorn und hinten, mit einem Niveau von 1 bis 10."),
    ("Vorher und nachher", "Vergleichen Sie zwei Untersuchungen Seite an Seite, verfolgen Sie 3 bis 6 Untersuchungen in Diagrammen (Pro) und teilen Sie ein Vorher-Nachher-Bild für Instagram mit verpixelten Gesichtern."),
    ("PDF-Berichte", "Annotierte Fotos und Winkeltabellen mit einem Tippen, in jeder der 8 Sprachen. Mit Pro mit Name und Logo Ihrer Praxis."),
    ("Foto-Einwilligung", "Klienten unterschreiben die Foto-Einwilligung auf dem Bildschirm, und sie wird in jedem Bericht vermerkt. Gesichter werden in Berichten standardmäßig verpixelt."),
    ("Saubere Bilder", "Der Hintergrund wird standardmäßig entfernt, sodass in Berichten und geteilten Bildern nur die Person zu sehen ist. Teilen Sie die annotierten Fotos als JPG für Notizen oder Präsentationen."),
    ("Ihre Notizen, Ihre Sprache", "Fügen Sie jedem Bericht Notizen hinzu. Der Bericht kann in einer anderen Sprache als die App sein, Größe und Gewicht metrisch oder imperial."),
    ("Klienten an einem Ort", "Jeder Klient bündelt Untersuchungen, Berichte und Verlauf, mit Suche. Unfertige Untersuchungen gehen dort weiter, wo sie aufgehört haben, und der Schnelltest braucht nicht einmal einen Klienten."),
    ("Anleitungen auf jedem Bildschirm", "Kurze Anleitungen erklären jeden Bildschirm beim ersten Mal, und die Aufnahme-Checkliste deckt Abstand, Kamerahöhe, Kleidung und Licht ab."),
  ],
  priv_h2='Konsequent <span class="hl">privat</span>',
  priv_p="Klienten, Fotos und Untersuchungen bleiben auf Ihrem Gerät. Kein Konto, kein Tracking. Das Backup ist optional und standardmäßig aus. Die Punkterkennung läuft auf dem Gerät.",
  pills=["Kein Konto", "Optionales Backup", "Keine Analytics", "Erkennung auf dem Gerät", "Verpixelte Gesichter"],
  priv_link="Datenschutzerklärung lesen →",
  price_h2="Kostenlos starten. Pro, wenn Sie wachsen.",
  price_sub="Alle Untersuchungsarten, Gelenkwinkel, Fokusbereiche, eigene Grenzwerte und Berichte sind kostenlos. Pro hebt die Limits auf und bringt Ihr Logo.",
  free=("Kostenlos", "0 US$", ["Bis zu 3 Klienten", "Alle Untersuchungsarten, Fotowinkel und Gelenkwinkel", "Eigene Grenzwerte", "PDF-Berichte", "Ein Vergleich pro Klient"]),
  pro=('2,99 US$ <small>/ Monat</small>', "oder 19,99 US$ / Jahr, mit 14 Tagen gratis",
       ["Unbegrenzte Klienten", "Unbegrenzte Vergleiche", "Verlauf über 3–6 Untersuchungen mit Diagrammen", "Name und Logo Ihrer Praxis in Berichten"]),
  price_note="Preise in USD; lokale Preise variieren je nach Land. Automatisch verlängertes Abo, jederzeit in Google Play kündbar.",
  gift=("1 Monat Pro für Ihr Feedback", "Sagen Sie uns unter Einstellungen → „Was fehlt in der App?“, was fehlt. Jede Antwort, ob positiv oder negativ, schaltet Pro für einen Monat frei."),
  uni=("1 Jahr Pro für Hochschulen", "Studierende und Lehrende der Physiotherapie erhalten ein Jahr Pro mit einem persönlichen Code. Fordern Sie ihn mit der E-Mail-Adresse Ihrer Hochschule an; private Adressen (Gmail, Hotmail, Outlook …) werden nicht akzeptiert.", "Code anfordern", "So funktioniert das Programm"),
  foot=("Datenschutz", "Nutzungsbedingungen", "Support"),
),
"it": dict(
  title="postural.fit · Foto posturali, angoli e referti PDF",
  desc="Documenta la postura dalle foto e segui i progressi tra le sedute. Punti posizionati per te, 30 angoli dalle foto, prima e dopo e referti PDF. Per fisioterapisti, osteopati, chiropratici, personal trainer e istruttori di Pilates. I dati restano sul tuo dispositivo; il backup è facoltativo.",
  og="Punti posizionati per te, 30 angoli dalle foto, prima e dopo e referti PDF. Gratis su Android.",
  nav=("Funzioni", "Prezzi", "Privacy"),
  h1="Foto posturali in <em>secondi</em>",
  lead="Fotografa il cliente, verifica i punti posizionati per te e ottieni angoli dalle foto, prima e dopo e un referto PDF da condividere. Su Android; iPhone e iPad in arrivo.",
  cta="Scaricala gratis su Google Play",
  phone_alt="postural.fit posiziona i punti su una foto posturale laterale",
  flow_h2='Dalla foto al referto in <span class="accent">pochi minuti</span>',
  flow_sub="Scatta, verifica i punti, leggi gli angoli, condividi. Scorri per vedere l'app.",
  video="L'app in 30 secondi",
  video_title="Video di presentazione di postural.fit",
  feat_h2="Tutto ciò che serve per documentare la postura",
  feat_sub="Pensata per fisioterapisti, osteopati, chiropratici, personal trainer e istruttori di Pilates.",
  cards=[
    ("Acquisizione guidata", "Valutazione rapida (solo laterale) oppure a 2, 3 o 4 viste. Lo scatto attende che il dispositivo sia in bolla, e ogni foto viene salvata subito. Puoi anche importare dalla galleria."),
    ("Punti automatici", "I punti vengono posizionati su ogni foto per te, e tu li trascini al posto giusto. Vista posteriore con i livelli vertebrali da C7 a L3."),
    ("30 angoli dalle foto", "Testa, spalle, tronco, colonna, bacino e ginocchia, inclusi angolo craniovertebrale, angolo Q e inclinazione pelvica. I valori oltre le soglie che imposti vengono evidenziati."),
    ("Angoli articolari dalle foto", "Spalla, gomito, polso, anca, ginocchio, caviglia, rachide cervicale e tronco. L'app trova l'articolazione, e ogni movimento mostra il range normale come riferimento."),
    ("Allineamento del tallone", "Una foto ravvicinata delle gambe da dietro, a piedi nudi o sui plantari. L'angolo del retropiede di ogni piede, letto come neutro, valgo o varo."),
    ("Punti di attenzione", "Segna i punti di attenzione su una figura del corpo frontale e posteriore, con un livello da 1 a 10."),
    ("Prima e dopo", "Confronta due valutazioni fianco a fianco, segui da 3 a 6 valutazioni nei grafici (Pro) e condividi un'immagine prima e dopo per Instagram con i volti pixelati."),
    ("Referti PDF", "Foto annotate e tabelle degli angoli con un tocco, in una qualsiasi delle 8 lingue. Con Pro, il nome e il logo del tuo studio."),
    ("Consenso fotografico", "Il cliente firma il consenso fotografico sullo schermo, ed è riportato in ogni referto. I volti sono pixelati nei referti per impostazione predefinita."),
    ("Immagini pulite", "Lo sfondo viene rimosso per impostazione predefinita, così nei referti e nelle immagini condivise si vede solo la persona. Condividi le foto annotate in JPG per appunti o presentazioni."),
    ("Le tue note, nella tua lingua", "Aggiungi note a qualsiasi referto. Il referto può essere in una lingua diversa da quella dell'app, e altezza e peso in unità metriche o imperiali."),
    ("Clienti in un unico posto", "Ogni cliente raccoglie valutazioni, referti e andamento, con ricerca. Le valutazioni incomplete riprendono da dove si erano fermate, e la valutazione rapida non richiede nemmeno un cliente."),
    ("Guide in ogni schermata", "Brevi guide spiegano ogni schermata la prima volta, e la checklist di acquisizione copre distanza, altezza della fotocamera, abbigliamento e luce."),
  ],
  priv_h2='Privacy per <span class="hl">scelta</span>',
  priv_p="Clienti, foto e valutazioni restano sul tuo dispositivo. Nessun account, nessun tracciamento. Il backup è facoltativo e disattivato per impostazione predefinita. Il rilevamento dei punti avviene sul dispositivo.",
  pills=["Nessun account", "Backup facoltativo", "Nessuna analisi", "Rilevamento sul dispositivo", "Volti pixelati"],
  priv_link="Leggi l'informativa sulla privacy →",
  price_h2="Inizia gratis. Passa a Pro quando cresci.",
  price_sub="Tutti i tipi di valutazione, angoli articolari, punti di attenzione, soglie personalizzate e referti sono gratuiti. Pro toglie i limiti e aggiunge il tuo marchio.",
  free=("Gratis", "0 US$", ["Fino a 3 clienti", "Tutti i tipi di valutazione, angoli dalle foto e angoli articolari", "Soglie personalizzate", "Referti PDF", "Un confronto per cliente"]),
  pro=('2,99 US$ <small>/ mese</small>', "oppure 19,99 US$ / anno, con 14 giorni di prova gratuita",
       ["Clienti illimitati", "Confronti illimitati", "Andamento di 3–6 valutazioni con grafici", "Il nome e il logo del tuo studio nei referti"]),
  price_note="Prezzi in USD; i prezzi locali variano in base al paese. Abbonamento con rinnovo automatico, disdici quando vuoi su Google Play.",
  gift=("1 mese di Pro per la tua opinione", 'Dicci cosa manca in Impostazioni → "Cosa manca nell\'app?". Qualsiasi risposta, positiva o negativa, attiva Pro per un mese.'),
  uni=("1 anno di Pro per le università", "Studenti e docenti di fisioterapia ricevono un anno di Pro con un codice personale. Richiedilo con l'e-mail del tuo istituto; gli indirizzi personali (Gmail, Hotmail, Outlook…) non sono accettati.", "Richiedi il tuo codice", "Come funziona il programma"),
  foot=("Privacy", "Termini d'uso", "Assistenza"),
),
"nl": dict(
  title="postural.fit · Houdingsfoto's, hoeken en pdf-rapporten",
  desc="Documenteer de houding met foto's en volg het verloop over sessies. Automatisch geplaatste punten, 30 fotohoeken, voor en na en pdf-rapporten. Voor fysiotherapeuten, osteopaten, chiropractors, personal trainers en pilatesdocenten. De gegevens blijven op je apparaat; een back-up is optioneel.",
  og="Automatisch geplaatste punten, 30 fotohoeken, voor en na en pdf-rapporten. Gratis op Android.",
  nav=("Functies", "Prijzen", "Privacy"),
  h1="Houdingsfoto's in <em>seconden</em>",
  lead="Fotografeer je cliënt, controleer de punten die voor je zijn geplaatst en krijg fotohoeken, voor en na en een pdf-rapport om te delen. Op Android; iPhone en iPad volgen binnenkort.",
  cta="Gratis downloaden op Google Play",
  phone_alt="postural.fit plaatst punten op een houdingsfoto van opzij",
  flow_h2='Van foto naar rapport in <span class="accent">minuten</span>',
  flow_sub="Fotograferen, punten controleren, hoeken aflezen, delen. Swipe door de app.",
  video="De app in 30 seconden",
  video_title="Introductievideo van postural.fit",
  feat_h2="Alles om de houding te documenteren",
  feat_sub="Ontwikkeld voor fysiotherapeuten, osteopaten, chiropractors, personal trainers en pilatesdocenten.",
  cards=[
    ("Begeleide opname", "Sneltest (alleen zijaanzicht) of onderzoeken met 2, 3 of 4 aanzichten. De sluiter wacht tot het toestel waterpas is, en elke foto wordt direct opgeslagen. Importeren uit je galerij kan ook."),
    ("Automatische punten", "Op elke foto worden de punten voor je geplaatst, en jij sleept ze op de juiste plek. Achteraanzicht met wervelkolomniveaus van C7 tot L3."),
    ("30 fotohoeken", "Hoofd, schouders, romp, wervelkolom, bekken en knieën, inclusief craniovertebrale hoek, Q-hoek en bekkenkanteling. Waarden boven je eigen grenswaarden worden gemarkeerd."),
    ("Gewrichtshoeken uit foto's", "Schouder, elleboog, pols, heup, knie, enkel, nek en romp. De app vindt het gewricht, en elke beweging toont het normale bereik ter referentie."),
    ("Hieluitlijning", "Een close-up van de onderbenen van achteren, blootsvoets of op de zolen. De achtervoethoek van elke voet, als neutraal, valgus of varus."),
    ("Aandachtspunten", "Markeer aandachtspunten op een lichaamsfiguur van voor- en achterzijde, met een niveau van 1 tot 10."),
    ("Voor en na", "Vergelijk twee onderzoeken naast elkaar, volg 3 tot 6 onderzoeken in grafieken (Pro) en deel een voor-en-na-afbeelding voor Instagram met gepixelde gezichten."),
    ("Pdf-rapporten", "Geannoteerde foto's en hoektabellen met één tik, in elk van de 8 talen. Met Pro de naam en het logo van je praktijk."),
    ("Fototoestemming", "Cliënten tekenen de fototoestemming op het scherm, en die wordt op elk rapport vermeld. Gezichten worden standaard gepixeld op rapporten."),
    ("Schone beelden", "De achtergrond wordt standaard verwijderd, zodat alleen de persoon op rapporten en gedeelde afbeeldingen staat. Deel de geannoteerde foto's als JPG voor notities of presentaties."),
    ("Jouw notities, jouw taal", "Voeg notities toe aan elk rapport. Het rapport kan in een andere taal zijn dan de app, en lengte en gewicht metrisch of imperiaal."),
    ("Cliënten op één plek", "Elke cliënt bundelt onderzoeken, rapporten en verloop, met zoeken. Onafgemaakte onderzoeken gaan verder waar ze stopten, en de sneltest heeft niet eens een cliënt nodig."),
    ("Uitleg op elk scherm", "Korte uitleg bij elk scherm de eerste keer, en de opnamechecklist behandelt afstand, camerahoogte, kleding en licht."),
  ],
  priv_h2='Standaard <span class="hl">privé</span>',
  priv_p="Cliënten, foto's en onderzoeken blijven op je apparaat. Geen account, geen tracking. De back-up is optioneel en staat standaard uit. De puntdetectie draait op het apparaat.",
  pills=["Geen account", "Optionele back-up", "Geen analytics", "Detectie op het apparaat", "Gepixelde gezichten"],
  priv_link="Lees het privacybeleid →",
  price_h2="Begin gratis. Ga voor Pro als je groeit.",
  price_sub="Alle onderzoekstypen, gewrichtshoeken, aandachtspunten, eigen grenswaarden en rapporten zijn gratis. Pro haalt de limieten weg en voegt je logo toe.",
  free=("Gratis", "US$ 0", ["Tot 3 cliënten", "Alle onderzoekstypen, fotohoeken en gewrichtshoeken", "Eigen grenswaarden", "Pdf-rapporten", "Eén vergelijking per cliënt"]),
  pro=('US$ 2,99 <small>/ maand</small>', "of US$ 19,99 / jaar, met 14 dagen gratis proberen",
       ["Onbeperkt cliënten", "Onbeperkt vergelijkingen", "Verloop van 3–6 onderzoeken in grafieken", "Naam en logo van je praktijk op rapporten"]),
  price_note="Prijzen in USD; lokale prijzen verschillen per land. Automatisch verlengend abonnement, altijd op te zeggen in Google Play.",
  gift=("1 maand Pro voor je feedback", "Vertel ons wat er mist via Instellingen → ‘Wat mist er in de app?’. Elk antwoord, positief of negatief, zet Pro een maand aan."),
  uni=("1 jaar Pro voor het onderwijs", "Studenten en docenten fysiotherapie krijgen een jaar Pro met een persoonlijke code. Vraag hem aan met het e-mailadres van je onderwijsinstelling; persoonlijke adressen (Gmail, Hotmail, Outlook…) worden niet geaccepteerd.", "Vraag je code aan", "Hoe het programma werkt"),
  foot=("Privacy", "Gebruiksvoorwaarden", "Support"),
),
"pl": dict(
  title="postural.fit · Zdjęcia postawy, kąty i raporty PDF",
  desc="Dokumentuj postawę na zdjęciach i śledź zmiany między sesjami. Punkty rozmieszczane automatycznie, 30 kątów ze zdjęć, przed i po oraz raporty PDF. Dla fizjoterapeutów, osteopatów, chiropraktyków, trenerów personalnych i instruktorów pilatesu. Dane zostają na Twoim urządzeniu; kopia zapasowa jest opcjonalna.",
  og="Punkty rozmieszczane automatycznie, 30 kątów ze zdjęć, przed i po oraz raporty PDF. Za darmo na Androida.",
  nav=("Funkcje", "Ceny", "Prywatność"),
  h1="Zdjęcia postawy w <em>sekundy</em>",
  lead="Zrób zdjęcie klientowi, sprawdź automatycznie rozmieszczone punkty i otrzymaj kąty ze zdjęć, porównanie przed i po oraz raport PDF do udostępnienia. Na Androida; iPhone i iPad wkrótce.",
  cta="Pobierz za darmo z Google Play",
  phone_alt="postural.fit rozmieszcza punkty na zdjęciu postawy z boku",
  flow_h2='Od zdjęcia do raportu w <span class="accent">kilka minut</span>',
  flow_sub="Zrób zdjęcie, sprawdź punkty, odczytaj kąty, udostępnij. Przewiń, aby zobaczyć aplikację.",
  video="Aplikacja w 30 sekund",
  video_title="Film prezentujący postural.fit",
  feat_h2="Wszystko, czego potrzebujesz do dokumentowania postawy",
  feat_sub="Stworzona dla fizjoterapeutów, osteopatów, chiropraktyków, trenerów personalnych i instruktorów pilatesu.",
  cards=[
    ("Prowadzona fotografia", "Szybkie badanie (tylko widok z boku) lub badania w 2, 3 albo 4 widokach. Migawka czeka, aż telefon będzie wypoziomowany, a każde zdjęcie zapisuje się od razu. Można też importować z galerii."),
    ("Automatyczne punkty", "Punkty są umieszczane na każdym zdjęciu automatycznie, a Ty przeciągasz je na właściwe miejsce. Widok z tyłu z poziomami kręgosłupa od C7 do L3."),
    ("30 kątów ze zdjęć", "Głowa, barki, tułów, kręgosłup, miednica i kolana, w tym kąt czaszkowo-kręgowy, kąt Q i pochylenie miednicy. Wartości powyżej ustawionych przez Ciebie progów są wyróżniane."),
    ("Kąty stawowe ze zdjęć", "Bark, łokieć, nadgarstek, biodro, kolano, staw skokowy, odcinek szyjny i tułów. Aplikacja odnajduje staw, a każdy ruch pokazuje zakres normy jako punkt odniesienia."),
    ("Ustawienie pięty", "Zdjęcie podudzi z bliska od tyłu, boso lub na wkładkach. Kąt tyłostopia każdej stopy jako neutralny, koślawy lub szpotawy."),
    ("Obszary uwagi", "Zaznaczaj obszary uwagi na sylwetce z przodu i z tyłu, z poziomem od 1 do 10."),
    ("Przed i po", "Porównaj dwa badania obok siebie, śledź od 3 do 6 badań na wykresach (Pro) i udostępnij obraz przed i po na Instagram z rozmytymi twarzami."),
    ("Raporty PDF", "Opisane zdjęcia i tabele kątów jednym dotknięciem, w każdym z 8 języków. Z Pro z nazwą i logo Twojego gabinetu."),
    ("Zgoda na zdjęcia", "Klient podpisuje zgodę na zdjęcia na ekranie, a jest ona odnotowana w każdym raporcie. Twarze są domyślnie rozmywane w raportach."),
    ("Czyste zdjęcia", "Tło jest domyślnie usuwane, więc na raportach i udostępnianych obrazach widać tylko osobę. Udostępniaj opisane zdjęcia jako JPG do notatek lub prezentacji."),
    ("Twoje notatki, Twój język", "Dodawaj notatki do każdego raportu. Raport może być w innym języku niż aplikacja, a wzrost i waga w jednostkach metrycznych lub imperialnych."),
    ("Klienci w jednym miejscu", "Każdy klient ma swoje badania, raporty i postępy w jednym miejscu, z wyszukiwaniem. Niedokończone badania wznawiają się tam, gdzie zostały przerwane, a szybkie badanie nie wymaga nawet klienta."),
    ("Przewodniki na każdym ekranie", "Krótkie przewodniki objaśniają każdy ekran za pierwszym razem, a lista kontrolna zdjęć obejmuje odległość, wysokość aparatu, strój i światło."),
  ],
  priv_h2='Prywatność <span class="hl">z założenia</span>',
  priv_p="Klienci, zdjęcia i badania pozostają na Twoim urządzeniu. Bez konta, bez śledzenia. Kopia zapasowa jest opcjonalna i domyślnie wyłączona. Wykrywanie punktów działa na urządzeniu.",
  pills=["Bez konta", "Opcjonalna kopia zapasowa", "Bez analityki", "Wykrywanie na urządzeniu", "Rozmyte twarze"],
  priv_link="Przeczytaj politykę prywatności →",
  price_h2="Zacznij za darmo. Przejdź na Pro, gdy się rozwiniesz.",
  price_sub="Wszystkie typy badań, kąty stawowe, obszary uwagi, własne progi i raporty są darmowe. Pro znosi limity i dodaje Twoją markę.",
  free=("Darmowa", "0 zł", ["Do 3 klientów", "Wszystkie typy badań, kąty ze zdjęć i kąty stawowe", "Własne progi", "Raporty PDF", "Jedno porównanie na klienta"]),
  pro=('11,99 zł <small>/ mies.</small>', "lub 79,99 zł / rok, z 14-dniowym okresem próbnym",
       ["Nielimitowani klienci", "Nielimitowane porównania", "Trend 3–6 badań na wykresach", "Nazwa i logo Twojego gabinetu w raportach"]),
  price_note="Ceny w Polsce w Google Play; w innych krajach obowiązują ceny lokalne. Subskrypcja odnawiana automatycznie, możesz ją anulować w każdej chwili w Google Play.",
  gift=("1 miesiąc Pro za Twoją opinię", "Napisz, czego brakuje, w Ustawienia → „Czego brakuje w aplikacji?”. Każda odpowiedź, dobra czy zła, włącza Pro na miesiąc."),
  uni=("1 rok Pro dla uczelni", "Studenci i wykładowcy fizjoterapii otrzymują rok Pro z osobistym kodem. Poproś o niego z adresu e-mail swojej uczelni; adresy prywatne (Gmail, Hotmail, Outlook…) nie są akceptowane.", "Poproś o kod", "Jak działa program"),
  foot=("Prywatność", "Warunki korzystania", "Pomoc"),
),
}


def store(path):  # store/listing-<lang>.txt in the posture repo: the last line is the disclaimer
    return path


def disclaimers():
    listing = Path.home() / "Documents/GitHub/posture/Apps/PostureAndroid/store"
    files = {"pt": "pt-BR", "es": "es-419", "fr": "fr-FR", "de": "de-DE", "it": "it-IT", "nl": "nl-NL", "pl": "pl-PL"}
    for l, f in files.items():
        T[l]["disclaimer"] = (listing / f"listing-{f}.txt").read_text().strip().splitlines()[-1]


def captions():
    """Screenshot alt texts: the store captions (posture repo, Apps/Posture/Tools/StoreArt/compose.py)."""
    import importlib.util
    p = Path.home() / "Documents/GitHub/posture/Apps/Posture/Tools/StoreArt/compose.py"
    spec = importlib.util.spec_from_file_location("compose", p)
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    # The site's images are the Play set from before the video slides (2.0); once they're replaced: c.android_slides().
    slides = [c.ANDROID_SWAP.get(n, (n, x)) for n, x in c.SLIDES if n != "10-goniometry-photo"]
    for l in ORDER[1:]:
        T[l]["alts"] = [slides[int(n) - 1][1][l][0].replace("*", "") for n in GALLERY]


def url(l):
    return SITE if l == "en" else f"{SITE}{l}/"


def page(l):
    t, up = T[l], ("" if l == "en" else "../")
    here = "./" if l == "en" else "./"
    home = {k: (up + ("" if k == "en" else f"{k}/")) or "./" for k in ORDER}
    play = f"{PLAY}&amp;hl={l}&amp;referrer=utm_source%3Dsite%26utm_medium%3Dhome_{l}"
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{url(k)}">' for k in ORDER)
    langs = "".join(f'<a href="{home[k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == l else "") + f">{NAMES[k]}</a>" for k in ORDER)
    ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "postural.fit", "sameAs": _lang.social_urls(l),
                     "operatingSystem": "Android", "applicationCategory": "HealthApplication", "inLanguage": l,
                     "description": t["og"], "url": url(l), "downloadUrl": PLAY,
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}, ensure_ascii=False, indent=2)
    cards = "\n".join(f'      <div class="card"><div class="ico">{i}</div><h3>{h}</h3>\n        <p>{p}</p></div>' for i, (h, p) in zip(ICONS, t["cards"]))
    gallery = "\n".join(f'      <img src="{up}shots/{l}/{n}.jpg" alt="{a}" loading="lazy">' for n, a in zip(GALLERY, t["alts"]))
    li = lambda xs: "\n".join(f"          <li>{x}</li>" for x in xs)
    pills = "".join(f"<span>{p}</span>" for p in t["pills"])
    f1, f2, f3 = t["foot"]
    extra = f'\n      <a href="{up}{_build_guide.PATH[l]}">{_build_guide.LABEL[l]}</a>'
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
{_lang.redirect({k: v for k, v in home.items() if k != "en"}) if l == "en" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="sF-4rRnD4zgvqzTn12Y1xLIdrszvlnWG_DARsKVSl40">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{url(l)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta name="theme-color" content="#0B1F2A">
<meta property="og:type" content="website">
<meta property="og:locale" content="{LOCALE[l]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["og"]}">
<meta property="og:url" content="{url(l)}">
<meta property="og:image" content="{SITE}shots/{l}/01.jpg">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav>
      <a class="brand" href="{here}"><img src="{up}mark.png" alt=""><span>postural<b>.</b>fit</span></a>
      <div class="links"><a href="#features">{t["nav"][0]}</a><a href="#pricing">{t["nav"][1]}</a><a href="{up}{_build_legal.PRIV[l]}">{t["nav"][2]}</a></div>
      <details class="lang"><summary aria-label="Language">🌐 {l.upper()}</summary><div>{langs}</div></details>
    </nav>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <a class="cta" href="{play}">{t["cta"]}</a>
    <p class="note">{" · ".join(NAMES[k] for k in ORDER)}</p>
    <img class="phone" src="{up}shots/{l}/01.jpg" alt="{t["phone_alt"]}">
  </div>
</header>
<div class="spacer"></div>

<section>
  <div class="wrap center">
    <h2>{t["flow_h2"]}</h2>
    <p class="sub">{t["flow_sub"]}</p>
    <div class="gallery">
{gallery}
    </div>
  </div>
</section>

<section id="video" style="padding-top:0">
  <div class="wrap center">
    <h2>{t["video"]}</h2>
    <div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{VIDEO[l]}?rel=0" title="{t["video_title"]}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
  </div>
</section>

<section id="features">
  <div class="wrap">
    <h2>{t["feat_h2"]}</h2>
    <p class="sub">{t["feat_sub"]}</p>
    <div class="features">
{cards}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="privacy">
      <h2>{t["priv_h2"]}</h2>
      <p>{t["priv_p"]}</p>
      <div class="pills">{pills}</div>
      <p style="margin-top:20px"><a href="{up}{_build_legal.PRIV[l]}" style="color:var(--lime)">{t["priv_link"]}</a></p>
    </div>
  </div>
</section>

<section id="pricing">
  <div class="wrap center">
    <h2>{t["price_h2"]}</h2>
    <p class="sub">{t["price_sub"]}</p>
    <div class="plans">
      <div class="plan">
        <h3>{t["free"][0]}</h3>
        <div class="price">{t["free"][1]}</div>
        <ul>
{li(t["free"][2])}
        </ul>
      </div>
      <div class="plan pro">
        <h3>Pro</h3>
        <div class="price">{t["pro"][0]}</div>
        <p style="color:var(--muted)">{t["pro"][1]}</p>
        <ul>
{li(t["pro"][2])}
        </ul>
      </div>
    </div>
    <p class="sub" style="margin-top:16px;font-size:.9rem">{t["price_note"]}</p>
    <div class="features" style="margin-top:32px;text-align:left">
      <div class="card"><div class="ico">💬</div><h3>{t["gift"][0]}</h3>
        <p>{t["gift"][1]}</p></div>
      <div class="card"><div class="ico">🎓</div><h3>{t["uni"][0]}</h3>
        <p>{t["uni"][1]} <a href="{FORM}">{t["uni"][2]}</a> · <a href="{up}{UNI_PATH[l]}">{t["uni"][3]}</a></p></div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <p class="disclaimer wrap">{t["disclaimer"]}</p>
</section>

<footer>
  <div class="wrap">
    <span>© 2026 postural<span class="dot">.</span>fit</span>
    <span>
      <a href="{up}{_build_legal.PRIV[l]}">{f1}</a>
      <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">{f2}</a>
      <a href="{up}{_build_legal.SUP[l]}">{f3}</a>{extra}
    </span>
  </div>
  <div class="wrap langs">{langs}</div>
  <div class="wrap langs">{_lang.social(l)}</div>
</footer>
{_lang.REMEMBER}
</body>
</html>
"""


if __name__ == "__main__":
    disclaimers()
    captions()
    for l in ORDER:
        out = ROOT / ("index.html" if l == "en" else f"{l}/index.html")
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(l))
        print("wrote", out.relative_to(ROOT))
    _build_uni.build()
    _build_guide.build(T)
    _build_angles.build(T)
    _build_legal.build(_build_uni.PATH, _build_uni.GUIDE, _build_uni.GUIDE_LABEL)
