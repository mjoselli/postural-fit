#!/usr/bin/env python3
"""The posture assessment guide (SEO landing page) in the 8 app languages. Called by _build.py with its texts (T), so
the feature cards, screenshot captions, prices and disclaimer are the home page's. Jekyll skips files starting with _."""
import json
from pathlib import Path

import _lang
import _build_angles
import _build_legal
from _build_uni import GUIDE as PATH, GUIDE_LABEL as LABEL, PATH as UNI_PATH

ROOT = Path(__file__).parent
SITE = "https://mjoselli.github.io/postural-fit/"
PLAY = "https://play.google.com/store/apps/details?id=fit.postural.app"
ORDER = ["en", "pt", "es", "fr", "de", "it", "nl", "pl"]
NAMES = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "de": "Deutsch", "it": "Italiano",
         "nl": "Nederlands", "pl": "Polski"}
CURRENCY = {"pt": "BRL", "pl": "PLN"}
CARDS = [3, 9, 6, 10, 11, 12]  # home page cards: joint angles, clean images, before/after, notes, clients, guides
ICONS = ["📸", "📍", "📐", "🦴", "🦶", "🗺️", "↔️", "📄", "✍️", "🖼️", "📝", "👥", "🧭"]

STYLE = """<style>
  .hero h1 { max-width: 18ch; }
  .hero .phones { display: flex; justify-content: center; gap: 20px; margin: 48px auto -120px; }
  .hero .phones img { width: 240px; border-radius: 24px; box-shadow: 0 40px 100px rgba(0,0,0,.5); }
  .hero .phones img + img { margin-top: 48px; }
  @media (max-width: 560px) { .hero .phones img + img { display: none; } }
  .prose { max-width: 46rem; }
  .prose p { color: var(--muted); margin-bottom: 14px; }
  ol.steps { list-style: none; counter-reset: s; padding: 0; display: grid; gap: 18px; max-width: 46rem; }
  ol.steps li { counter-increment: s; display: grid; grid-template-columns: 40px 1fr; gap: 14px; }
  ol.steps li::before { content: counter(s); width: 40px; height: 40px; border-radius: 50%; display: grid; place-items: center;
    background: var(--teal); color: #fff; font-weight: 800; }
  ol.steps p { color: var(--muted); }
  .table-wrap { overflow-x: auto; max-width: 52rem; }
  table { border-collapse: collapse; width: 100%; background: var(--surface); border: 1px solid var(--line); border-radius: 16px; overflow: hidden; font-size: .97rem; }
  th, td { text-align: left; padding: 12px 16px; border-top: 1px solid var(--line); vertical-align: top; }
  th { background: rgba(45,212,191,.12); font-weight: 700; border-top: 0; }
  td:first-child { font-weight: 600; }
  td { color: var(--muted); } td:first-child { color: var(--text); }
  ul.check { list-style: none; padding: 0; display: grid; gap: 10px; max-width: 46rem; }
  ul.check li { padding-left: 28px; position: relative; color: var(--muted); }
  ul.check li::before { content: "✓"; position: absolute; left: 4px; color: var(--teal); font-weight: 800; }
  .faq { max-width: 46rem; display: grid; gap: 10px; }
  .faq details { background: var(--surface); border: 1px solid var(--line); border-radius: 16px; padding: 16px 20px; }
  .faq summary { font-weight: 700; cursor: pointer; }
  .faq details p { color: var(--muted); margin-top: 10px; }
  .gallery.six { grid-auto-columns: 200px; }
  .cta-band { text-align: center; }
  .cta-band .cta { margin-top: 20px; }
</style>"""

G = {
"en": dict(
  title="Posture assessment app with photos for physical therapists | postural.fit",
  desc="Do photo-based posture assessments on your phone: automatic anatomical points, 30 angles (CVA, Q-angle, pelvic tilt), before and after, and PDF reports. For physical therapy, chiropractic and Pilates. Free on Android.",
  og_title="Posture assessment app with photos | postural.fit",
  og="Automatic anatomical points, 30 posture angles, before and after, and PDF reports. Free on Android.",
  nav=("How to", "Angles", "Pricing", "FAQ"),
  h1="<em>Posture assessment</em> app with photos",
  lead="Photograph your client, check the anatomical points placed for you, and get posture angles, before and after, and a PDF report on your phone. For physical therapists, chiropractors, Pilates instructors and personal trainers.",
  note="Android · iPhone coming soon · No account, optional backup",
  what_h="What is photo-based posture assessment",
  what=["Photo-based posture assessment, also called photogrammetry, records the client in standard views (front, side and back) and measures angles between anatomical landmarks such as the tragus of the ear, the acromion, the anterior superior iliac spine (ASIS) and the malleolus. Compared with eyeballing against a posture grid, it leaves a record you can measure, keep and compare at re-assessment.",
        "Done on paper, with a ruler and protractor over the image, photogrammetry takes time. postural.fit does that work on your phone: it places the points automatically, lets you check each one and calculates the angles right away.",
        "Keep the limits in mind: a photo is a 2D projection, and the result depends on camera position, the client's posture at that moment and the points marked. The angles support clinical reasoning and documentation; they don't replace the physical examination or make a diagnosis."],
  how_h="How to do a posture assessment in postural.fit", how_sub="A 4-view assessment takes a few minutes.",
  steps=[("Add the client and their consent", "Name, plus optional sex, height and weight. The client signs photo consent on screen, and it's noted on the report."),
         ("Choose the exam and take the photos", "Quick (side only), 2, 3 or 4 views, plus joint angles, heel alignment and a focus-area map. The shutter waits until the phone is level, and each photo is saved right away."),
         ("Check the anatomical points", "Points are placed automatically. Drag to adjust; orange points are estimates and need checking. In the back view, the spine runs from C7 to L3."),
         ("Read the angles and create the report", "The summary highlights angles above the limits you set. The PDF report has the annotated photos with faces pixelated."),
         ("Re-assess and compare", "Put two exams side by side to show before and after, or follow 3 to 6 exams on charts.")],
  more_h="More in the app",
  ang_h="Angles and measures", ang_sub="30 posture angles across the front, side and back views, plus joint angles and rearfoot.",
  th=("Measure", "What it shows"),
  rows=[("Craniovertebral angle (CVA)", "Head position relative to C7 in the side view; a smaller value means a more forward head."),
        ("Head tilt and shift", "Alignment of the eyes and head relative to the midline, from the front and the back."),
        ("Shoulder height", "Height difference between the acromions."),
        ("Pelvic tilt", "ASIS alignment from the front, and the ASIS–PSIS relation from the side."),
        ("Q-angle", "Angle between the ASIS–patella line and the patella–tibial tuberosity line, for each knee."),
        ("Trunk shifts", "Shift of the upper and middle trunk relative to the pelvis, in the back view."),
        ("Rearfoot", "Heel angle of each foot, classed as neutral, valgus or varus."),
        ("Joint angles from photos", "Shoulder, elbow, wrist, hip, knee, ankle, neck and trunk, with range of motion.")],
  ang_note="The limits that highlight an angle come with reference values, and you can adjust them in Settings on any plan.",
  tips_h="Tips for posture photos", tips_sub="Good results start with the photo.",
  tips=["About 3 m (10 ft) between camera and client. Mark the camera's and the client's spots on the floor.",
        "Camera at mid-trunk height, ideally on a tripod, parallel to the wall behind the client and centred on them.",
        "Feet hip-width apart and pointing forward, arms relaxed at the sides, looking ahead. Don't correct the posture.",
        "Shorts and a fitted top or sports bra, so shoulders, waist, hips and knees are visible. Hair away from the ears and neck.",
        "A plain wall with even light. Avoid strong backlight from a window.",
        "Same room, setup and clothing at re-assessments, so the comparison shows the client and not the setup."],
  priv_h='Privacy and <span class="hl">data protection</span>',
  priv_p="Clients, photos and exams stay on your phone. No account, and backup is optional (off by default). Photo consent is recorded, and faces are pixelated on reports and shared images.",
  pills=["No account", "Optional backup", "Signed consent", "Faces pixelated", "Works offline"],
  price_h="Start free", price_sub="The free plan already does the full posture assessment. Pro removes the limits and adds your brand.",
  price="US$2.99 a month or US$19.99 a year, with a 14-day free trial on the annual plan (local prices vary)",
  faq=[("Does postural.fit diagnose?", "No. The app measures angles from points the professional checks on the photo and organizes the documentation. Clinical interpretation and any treatment decision are the professional's. It is not a medical device."),
       ("Are the angles accurate?", "They are 2D estimates that depend on camera position, the client's posture and the points checked. That's why the app guides the capture and shows when a change between exams is within measurement error (about 5° for head and neck and 3° for other angles)."),
       ("Do I need skin markers?", "No. The app places the anatomical points on the photo automatically and you drag each one into place. If you already use markers, they help you check the points."),
       ("Does it work offline?", "Yes. Point detection runs on the phone, and clients, photos and exams stay on the device. No account, and backup is optional (off by default)."),
       ("How much does it cost?", "The free plan includes every exam type, the angles, joint angles from photos and PDF reports, for up to 3 clients. Pro adds unlimited clients and comparisons, trend charts and reports with your clinic's brand, for {PRICE}."),
       ("Is there an iPhone version?", "The iPhone and iPad version is coming soon to the App Store. Today the app is available for Android on Google Play.")],
  faq_h="Frequently asked questions",
  band="Do your next posture assessment on your phone",
  home="Home",
),
"pt": dict(
  title="App de avaliação postural por foto para fisioterapeutas | postural.fit",
  desc="Faça a avaliação postural por foto no celular: pontos anatômicos automáticos, 30 ângulos (CVA, ângulo Q, inclinação pélvica), antes e depois e relatório em PDF. Para fisioterapia, Pilates e RPG. Grátis no Android.",
  og_title="App de avaliação postural por foto | postural.fit",
  og="Pontos anatômicos automáticos, 30 ângulos posturais, antes e depois e relatório em PDF. Grátis no Android.",
  nav=("Como fazer", "Ângulos", "Preços", "Perguntas"),
  h1="App de <em>avaliação postural</em> por foto",
  lead="Fotografe o cliente, confira os pontos anatômicos marcados para você e tenha os ângulos posturais, o antes e depois e o relatório em PDF no celular. Para fisioterapeutas, instrutores de Pilates e profissionais de RPG e educação física.",
  note="Android · iPhone em breve · Sem conta, backup opcional",
  what_h="O que é a avaliação postural por foto",
  what=["A avaliação postural por foto, também chamada de fotogrametria, registra o cliente em vistas padronizadas (de frente, de lado e de costas) e mede ângulos entre pontos anatômicos, como o trago da orelha, o acrômio, a espinha ilíaca anterossuperior (EIAS) e o maléolo. Comparada à observação a olho nu com o simetrógrafo, ela deixa um registro que pode ser medido, guardado e comparado na reavaliação.",
        "Feita em papel, com régua e transferidor sobre a imagem, a fotogrametria leva tempo. O postural.fit faz esse trabalho no celular: posiciona os pontos automaticamente, deixa você conferir cada um e calcula os ângulos na hora.",
        "É importante lembrar os limites: a foto é uma projeção em 2D, e o resultado depende da posição da câmera, da postura do cliente no momento e dos pontos marcados. Os ângulos apoiam o raciocínio clínico e a documentação; eles não substituem o exame físico nem fazem diagnóstico."],
  how_h="Como fazer a avaliação postural no postural.fit", how_sub="Uma avaliação de 4 vistas leva poucos minutos.",
  steps=[("Cadastre o cliente e o consentimento", "Nome, sexo, altura e peso opcionais. O cliente assina o consentimento de uso das fotos na tela, e isso aparece no relatório."),
         ("Escolha o exame e fotografe", "Rápido (só lateral), 2, 3 ou 4 vistas, além de goniometria, alinhamento do calcanhar e mapa de pontos de atenção. O disparo espera o celular ficar nivelado, e cada foto é salva na hora."),
         ("Confira os pontos anatômicos", "Os pontos aparecem marcados automaticamente. Arraste para ajustar; os pontos em laranja são estimativas e pedem conferência. Na vista posterior, a coluna vai de C7 a L3."),
         ("Veja os ângulos e gere o relatório", "O resumo destaca os ângulos acima dos limites que você define. O relatório em PDF sai com as fotos anotadas e o rosto pixelado."),
         ("Reavalie e compare", "Coloque dois exames lado a lado para mostrar o antes e depois, ou acompanhe de 3 a 6 exames em gráficos.")],
  more_h="Mais recursos do app",
  card_titles={3: "Goniometria por foto"},  # Brazilian search term
  ang_h="Ângulos e medidas da avaliação", ang_sub="30 ângulos posturais nas vistas anterior, laterais e posterior, além de goniometria e retropé.",
  th=("Medida", "O que mostra"),
  rows=[("Ângulo craniovertebral (CVA)", "Posição da cabeça em relação a C7 na vista lateral; um valor menor indica a cabeça mais anteriorizada."),
        ("Inclinação e deslocamento da cabeça", "Alinhamento dos olhos e da cabeça em relação à linha média, de frente e de costas."),
        ("Altura dos ombros", "Diferença de altura entre os acrômios."),
        ("Inclinação pélvica", "Alinhamento das EIAS de frente e relação entre EIAS e EIPS de lado."),
        ("Ângulo Q", "Ângulo entre a linha EIAS–patela e a linha patela–tuberosidade da tíbia, em cada joelho."),
        ("Desvios do tronco", "Deslocamento do tronco superior e médio em relação à pelve, na vista posterior."),
        ("Retropé", "Ângulo do calcanhar de cada pé, classificado como neutro, valgo ou varo."),
        ("Goniometria por foto", "Ombro, cotovelo, punho, quadril, joelho, tornozelo, pescoço e tronco, com a amplitude de movimento.")],
  ang_note="Os limites que destacam um ângulo vêm com valores de referência e podem ser ajustados por você nos Ajustes, em qualquer plano.",
  tips_h="Dicas para fotos de avaliação postural", tips_sub="A qualidade do resultado começa na foto.",
  tips=["Cerca de 3 m entre a câmera e o cliente. Marque no chão o lugar da câmera e o do cliente.",
        "Câmera na altura do meio do tronco, de preferência num tripé, paralela à parede atrás do cliente e centralizada nele.",
        "Pés afastados na largura do quadril, apontando para a frente, braços relaxados ao lado do corpo, olhando para a frente. Não corrija a postura.",
        "Short e blusa justa ou top, para que ombros, cintura, quadris e joelhos fiquem visíveis. Cabelo longe das orelhas e do pescoço.",
        "Uma parede lisa com luz uniforme. Evite contraluz forte de janela.",
        "Mesma sala, montagem e roupa nas reavaliações, para que a comparação mostre o cliente e não a montagem."],
  priv_h='Privacidade e <span class="hl">LGPD</span>',
  priv_p="Clientes, fotos e exames ficam no seu celular. Não há conta, e o backup é opcional (vem desligado). O consentimento de uso das fotos fica registrado, e os rostos são pixelados nos relatórios e nas imagens compartilhadas.",
  pills=["Sem conta", "Backup opcional", "Consentimento assinado", "Rosto pixelado", "Funciona offline"],
  price_h="Comece grátis", price_sub="O plano gratuito já faz a avaliação postural completa. O Pro tira os limites e coloca a sua marca.",
  price="R$ 14,90 por mês ou R$ 99,90 por ano, com 14 dias grátis no plano anual",
  faq=[("O postural.fit faz diagnóstico?", "Não. O app mede ângulos a partir de pontos que o profissional confere na foto e organiza a documentação. A interpretação clínica e qualquer decisão de tratamento são do profissional. Não é um dispositivo médico."),
       ("Os ângulos são precisos?", "São estimativas em 2D que dependem da posição da câmera, da postura do cliente e dos pontos conferidos. Por isso o app guia a captura e mostra quando uma mudança entre exames está dentro do erro de medida (cerca de 5° para cabeça e pescoço e 3° para os demais ângulos)."),
       ("Preciso de marcadores adesivos na pele?", "Não é obrigatório. O app posiciona os pontos anatômicos automaticamente sobre a foto e você arrasta cada um para o lugar certo. Se você já usa marcadores, eles ajudam a conferir os pontos."),
       ("Funciona sem internet?", "Sim. A detecção dos pontos roda no próprio celular, e clientes, fotos e exames ficam no aparelho. Não há conta, e o backup é opcional (vem desligado)."),
       ("Quanto custa?", "O plano gratuito inclui todos os tipos de exame, os ângulos, a goniometria por foto e o relatório em PDF, para até 3 clientes. O Pro libera clientes ilimitados, comparações, gráficos de evolução e o relatório com a marca da clínica, por {PRICE}."),
       ("Tem para iPhone?", "A versão para iPhone e iPad chega em breve à App Store. Hoje o app está disponível para Android no Google Play.")],
  faq_h="Perguntas frequentes",
  band="Faça sua próxima avaliação postural no celular",
  home="Página inicial",
),
"es": dict(
  title="App de evaluación postural con fotos para fisioterapeutas | postural.fit",
  desc="Haz la evaluación postural con fotos en el teléfono: puntos anatómicos automáticos, 30 ángulos (CVA, ángulo Q, inclinación pélvica), antes y después e informe PDF. Para fisioterapia, quiropráctica y Pilates. Gratis en Android.",
  og_title="App de evaluación postural con fotos | postural.fit",
  og="Puntos anatómicos automáticos, 30 ángulos posturales, antes y después e informe PDF. Gratis en Android.",
  nav=("Cómo hacerla", "Ángulos", "Precios", "Preguntas"),
  h1="App de <em>evaluación postural</em> con fotos",
  lead="Fotografía a tu paciente, revisa los puntos anatómicos que la app marca por ti y obtén los ángulos posturales, el antes y después y el informe PDF en el teléfono. Para fisioterapeutas, quiroprácticos, instructores de Pilates y entrenadores personales.",
  note="Android · iPhone muy pronto · Sin cuenta, copia de seguridad opcional",
  what_h="Qué es la evaluación postural con fotos",
  what=["La evaluación postural con fotos, también llamada fotogrametría, registra al paciente en vistas estandarizadas (de frente, de perfil y de espalda) y mide ángulos entre puntos anatómicos como el trago de la oreja, el acromion, la espina ilíaca anterosuperior (EIAS) y el maléolo. Frente a la observación a simple vista con el posturógrafo, deja un registro que se puede medir, guardar y comparar en la reevaluación.",
        "Hecha en papel, con regla y transportador sobre la imagen, la fotogrametría lleva tiempo. postural.fit hace ese trabajo en el teléfono: coloca los puntos automáticamente, te deja revisar cada uno y calcula los ángulos al instante.",
        "Conviene recordar los límites: la foto es una proyección en 2D, y el resultado depende de la posición de la cámara, de la postura del paciente en ese momento y de los puntos marcados. Los ángulos apoyan el razonamiento clínico y la documentación; no sustituyen la exploración física ni hacen diagnóstico."],
  how_h="Cómo hacer la evaluación postural en postural.fit", how_sub="Una evaluación de 4 vistas lleva pocos minutos.",
  steps=[("Registra al paciente y su consentimiento", "Nombre y, de forma opcional, sexo, altura y peso. El paciente firma el consentimiento de imagen en la pantalla, y queda indicado en el informe."),
         ("Elige la evaluación y toma las fotos", "Rápida (solo lateral), de 2, 3 o 4 vistas, además de ángulos articulares, alineación del talón y mapa de puntos de atención. El disparador espera a que el teléfono esté nivelado, y cada foto se guarda al momento."),
         ("Revisa los puntos anatómicos", "Los puntos aparecen marcados automáticamente. Arrástralos para ajustarlos; los puntos naranjas son estimaciones y conviene revisarlos. En la vista posterior, la columna va de C7 a L3."),
         ("Lee los ángulos y crea el informe", "El resumen resalta los ángulos por encima de los límites que defines. El informe PDF incluye las fotos anotadas con los rostros pixelados."),
         ("Reevalúa y compara", "Pon dos evaluaciones lado a lado para mostrar el antes y después, o sigue de 3 a 6 evaluaciones en gráficas.")],
  more_h="Más funciones de la app",
  ang_h="Ángulos y medidas de la evaluación", ang_sub="30 ángulos posturales en las vistas anterior, laterales y posterior, además de ángulos articulares y retropié.",
  th=("Medida", "Qué muestra"),
  rows=[("Ángulo craneovertebral (CVA)", "Posición de la cabeza respecto a C7 en la vista lateral; un valor menor indica la cabeza más adelantada."),
        ("Inclinación y desplazamiento de la cabeza", "Alineación de los ojos y de la cabeza respecto a la línea media, de frente y de espalda."),
        ("Altura de los hombros", "Diferencia de altura entre los acromiones."),
        ("Inclinación pélvica", "Alineación de las EIAS de frente y relación entre EIAS y EIPS de perfil."),
        ("Ángulo Q", "Ángulo entre la línea EIAS–rótula y la línea rótula–tuberosidad tibial, en cada rodilla."),
        ("Desviaciones del tronco", "Desplazamiento del tronco superior y medio respecto a la pelvis, en la vista posterior."),
        ("Retropié", "Ángulo del talón de cada pie, clasificado como neutro, valgo o varo."),
        ("Ángulos articulares con fotos", "Hombro, codo, muñeca, cadera, rodilla, tobillo, cuello y tronco, con el rango de movimiento.")],
  ang_note="Los límites que resaltan un ángulo vienen con valores de referencia y puedes ajustarlos en Ajustes, en cualquier plan.",
  tips_h="Consejos para las fotos de evaluación postural", tips_sub="La calidad del resultado empieza en la foto.",
  tips=["Unos 3 m entre la cámara y el paciente. Marca en el suelo el lugar de la cámara y el del paciente.",
        "Cámara a la altura de la mitad del tronco, mejor en un trípode, paralela a la pared detrás del paciente y centrada en él.",
        "Pies separados al ancho de la cadera y mirando al frente, brazos relajados a los lados, mirada al frente. No corrijas la postura.",
        "Pantalón corto y camiseta ajustada o top, para que se vean hombros, cintura, caderas y rodillas. El pelo lejos de las orejas y el cuello.",
        "Una pared lisa con luz uniforme. Evita el contraluz fuerte de una ventana.",
        "Misma sala, montaje y ropa en las reevaluaciones, para que la comparación muestre al paciente y no el montaje."],
  priv_h='Privacidad y <span class="hl">protección de datos</span>',
  priv_p="Pacientes, fotos y evaluaciones se quedan en tu teléfono. Sin cuenta, y la copia de seguridad es opcional (viene desactivada). El consentimiento de imagen queda registrado, y los rostros se pixelan en los informes y en las imágenes compartidas.",
  pills=["Sin cuenta", "Copia de seguridad opcional", "Consentimiento firmado", "Rostros pixelados", "Funciona sin conexión"],
  price_h="Empieza gratis", price_sub="El plan gratuito ya hace la evaluación postural completa. Pro quita los límites y agrega tu marca.",
  price="US$2.99 al mes o US$19.99 al año, con 14 días gratis en el plan anual (el precio local varía según el país)",
  faq=[("¿postural.fit hace diagnósticos?", "No. La app mide ángulos a partir de puntos que el profesional revisa en la foto y organiza la documentación. La interpretación clínica y cualquier decisión de tratamiento son del profesional. No es un dispositivo médico."),
       ("¿Los ángulos son precisos?", "Son estimaciones en 2D que dependen de la posición de la cámara, de la postura del paciente y de los puntos revisados. Por eso la app guía la captura y muestra cuándo un cambio entre evaluaciones está dentro del error de medida (unos 5° para cabeza y cuello y 3° para los demás ángulos)."),
       ("¿Necesito marcadores adhesivos en la piel?", "No es obligatorio. La app coloca los puntos anatómicos sobre la foto automáticamente y tú arrastras cada uno a su lugar. Si ya usas marcadores, ayudan a revisar los puntos."),
       ("¿Funciona sin internet?", "Sí. La detección de puntos se hace en el propio teléfono, y pacientes, fotos y evaluaciones se quedan en el dispositivo. Sin cuenta, y la copia de seguridad es opcional (viene desactivada)."),
       ("¿Cuánto cuesta?", "El plan gratuito incluye todos los tipos de evaluación, los ángulos, los ángulos articulares con fotos y el informe PDF, para hasta 3 pacientes. Pro agrega pacientes y comparaciones ilimitados, gráficas de evolución y el informe con la marca de tu clínica, por {PRICE}."),
       ("¿Hay versión para iPhone?", "La versión para iPhone y iPad llegará pronto a la App Store. Hoy la app está disponible para Android en Google Play.")],
  faq_h="Preguntas frecuentes",
  band="Haz tu próxima evaluación postural en el teléfono",
  home="Inicio",
),
"fr": dict(
  title="Appli de bilan postural par photo pour kinés | postural.fit",
  desc="Faites le bilan postural par photo sur votre téléphone : repères anatomiques automatiques, 30 angles (ACV, angle Q, bascule du bassin), avant/après et rapport PDF. Pour kinésithérapeutes, ostéopathes, chiropracteurs et Pilates. Gratuit sur Android.",
  og_title="Appli de bilan postural par photo | postural.fit",
  og="Repères anatomiques automatiques, 30 angles posturaux, avant/après et rapport PDF. Gratuit sur Android.",
  nav=("Méthode", "Angles", "Tarifs", "FAQ"),
  h1="Appli de <em>bilan postural</em> par photo",
  lead="Photographiez votre patient, vérifiez les repères anatomiques placés pour vous et obtenez les angles posturaux, l'avant/après et le rapport PDF sur votre téléphone. Pour kinésithérapeutes, ostéopathes, chiropracteurs, instructeurs de Pilates et coachs sportifs.",
  note="Android · iPhone bientôt · Aucun compte, sauvegarde facultative",
  what_h="Qu'est-ce que le bilan postural par photo ?",
  what=["Le bilan postural par photo, aussi appelé photogrammétrie, enregistre le patient dans des vues standardisées (de face, de profil et de dos) et mesure des angles entre des repères anatomiques comme le tragus, l'acromion, l'épine iliaque antéro-supérieure (EIAS) et la malléole. Par rapport à l'observation à l'œil nu devant un quadrillage, il laisse une trace que l'on peut mesurer, conserver et comparer lors du bilan suivant.",
        "Réalisée sur papier, avec règle et rapporteur sur l'image, la photogrammétrie prend du temps. postural.fit fait ce travail sur le téléphone : il place les repères automatiquement, vous laisse vérifier chacun d'eux et calcule les angles aussitôt.",
        "Gardez en tête les limites : la photo est une projection en 2D, et le résultat dépend de la position de l'appareil, de la posture du patient à ce moment-là et des repères placés. Les angles soutiennent le raisonnement clinique et la documentation ; ils ne remplacent pas l'examen clinique et ne posent pas de diagnostic."],
  how_h="Comment faire un bilan postural avec postural.fit", how_sub="Un bilan à 4 vues prend quelques minutes.",
  steps=[("Créez le patient et recueillez son consentement", "Nom, et en option sexe, taille et poids. Le patient signe le consentement photo à l'écran, et il est noté sur le rapport."),
         ("Choisissez l'examen et prenez les photos", "Rapide (côté seulement), à 2, 3 ou 4 vues, ainsi que les angles articulaires, l'alignement du talon et la carte des points d'attention. Le déclencheur attend que l'appareil soit de niveau, et chaque photo est enregistrée aussitôt."),
         ("Vérifiez les repères anatomiques", "Les repères sont placés automatiquement. Faites-les glisser pour ajuster ; les repères orange sont des estimations à vérifier. Sur la vue de dos, la colonne va de C7 à L3."),
         ("Lisez les angles et créez le rapport", "Le résumé met en évidence les angles au-delà des limites que vous fixez. Le rapport PDF contient les photos annotées, visages pixelisés."),
         ("Refaites le bilan et comparez", "Placez deux examens côte à côte pour montrer l'avant/après, ou suivez 3 à 6 examens sur des graphiques.")],
  more_h="Autres fonctions de l'appli",
  ang_h="Angles et mesures du bilan", ang_sub="30 angles posturaux sur les vues de face, de profil et de dos, plus les angles articulaires et l'arrière-pied.",
  th=("Mesure", "Ce qu'elle montre"),
  rows=[("Angle craniovertébral (ACV)", "Position de la tête par rapport à C7 sur la vue de profil ; une valeur plus faible indique une tête plus antériorisée."),
        ("Inclinaison et décalage de la tête", "Alignement des yeux et de la tête par rapport à la ligne médiane, de face et de dos."),
        ("Hauteur des épaules", "Différence de hauteur entre les acromions."),
        ("Bascule du bassin", "Alignement des EIAS de face, et relation entre EIAS et EIPS de profil."),
        ("Angle Q", "Angle entre la ligne EIAS–rotule et la ligne rotule–tubérosité tibiale, pour chaque genou."),
        ("Décalages du tronc", "Décalage du haut et du milieu du tronc par rapport au bassin, sur la vue de dos."),
        ("Arrière-pied", "Angle du talon de chaque pied, classé neutre, valgus ou varus."),
        ("Angles articulaires sur photo", "Épaule, coude, poignet, hanche, genou, cheville, cou et tronc, avec l'amplitude articulaire.")],
  ang_note="Les limites qui mettent un angle en évidence ont des valeurs de référence, et vous pouvez les ajuster dans Réglages, avec tous les forfaits.",
  tips_h="Conseils pour les photos de bilan postural", tips_sub="La qualité du résultat commence par la photo.",
  tips=["Environ 3 m entre l'appareil et le patient. Marquez au sol l'emplacement de l'appareil et celui du patient.",
        "Appareil à mi-hauteur du tronc, de préférence sur un trépied, parallèle au mur derrière le patient et centré sur lui.",
        "Pieds écartés de la largeur du bassin et orientés vers l'avant, bras relâchés le long du corps, regard droit devant. Ne corrigez pas la posture.",
        "Short et haut ajusté ou brassière, pour que les épaules, la taille, les hanches et les genoux soient visibles. Cheveux dégagés des oreilles et du cou.",
        "Un mur uni avec une lumière homogène. Évitez le fort contre-jour d'une fenêtre.",
        "Même pièce, même installation et même tenue lors des bilans suivants, pour que la comparaison montre le patient et non l'installation."],
  priv_h='Confidentialité et <span class="hl">RGPD</span>',
  priv_p="Patients, photos et examens restent sur votre téléphone. Aucun compte, et la sauvegarde est facultative (désactivée par défaut). Le consentement photo est enregistré, et les visages sont pixelisés sur les rapports et les images partagées.",
  pills=["Aucun compte", "Sauvegarde facultative", "Consentement signé", "Visages pixelisés", "Fonctionne hors ligne"],
  price_h="Commencez gratuitement", price_sub="La version gratuite fait déjà le bilan postural complet. Pro lève les limites et ajoute votre identité.",
  price="2,99 US$ par mois ou 19,99 US$ par an, avec 14 jours d'essai gratuit sur l'abonnement annuel (les prix locaux varient selon le pays)",
  faq=[("postural.fit pose-t-il un diagnostic ?", "Non. L'appli mesure des angles à partir de repères que le praticien vérifie sur la photo et organise la documentation. L'interprétation clinique et toute décision de traitement reviennent au praticien. Ce n'est pas un dispositif médical."),
       ("Les angles sont-ils précis ?", "Ce sont des estimations en 2D qui dépendent de la position de l'appareil, de la posture du patient et des repères vérifiés. C'est pourquoi l'appli guide la prise de vue et indique quand un changement entre deux examens reste dans l'erreur de mesure (environ 5° pour la tête et le cou, 3° pour les autres angles)."),
       ("Faut-il des marqueurs adhésifs sur la peau ?", "Ce n'est pas obligatoire. L'appli place les repères anatomiques sur la photo automatiquement et vous faites glisser chacun à sa place. Si vous utilisez déjà des marqueurs, ils aident à vérifier les repères."),
       ("Fonctionne-t-elle sans internet ?", "Oui. La détection des repères se fait sur le téléphone, et patients, photos et examens restent sur l'appareil. Aucun compte, et la sauvegarde est facultative (désactivée par défaut)."),
       ("Combien ça coûte ?", "La version gratuite comprend tous les types d'examen, les angles, les angles articulaires sur photo et le rapport PDF, pour 3 patients au maximum. Pro ajoute les patients et comparaisons illimités, les graphiques de tendance et le rapport aux couleurs de votre cabinet, pour {PRICE}."),
       ("Existe-t-il une version iPhone ?", "La version iPhone et iPad arrive bientôt sur l'App Store. Aujourd'hui, l'appli est disponible pour Android sur Google Play.")],
  faq_h="Questions fréquentes",
  band="Faites votre prochain bilan postural sur votre téléphone",
  home="Accueil",
),
"de": dict(
  title="Haltungsanalyse-App mit Fotos für Physiotherapeuten | postural.fit",
  desc="Haltungsanalyse per Foto auf dem Smartphone: automatische anatomische Punkte, 30 Winkel (CVA, Q-Winkel, Beckenkippung), Vorher/Nachher und PDF-Bericht. Für Physiotherapie, Osteopathie, Chiropraktik und Pilates. Kostenlos für Android.",
  og_title="Haltungsanalyse-App mit Fotos | postural.fit",
  og="Automatische anatomische Punkte, 30 Haltungswinkel, Vorher/Nachher und PDF-Bericht. Kostenlos für Android.",
  nav=("Ablauf", "Winkel", "Preise", "FAQ"),
  h1="App für die <em>Haltungsanalyse</em> per Foto",
  lead="Fotografieren Sie Ihre Klienten, prüfen Sie die automatisch gesetzten anatomischen Punkte und erhalten Sie Haltungswinkel, Vorher/Nachher und den PDF-Bericht auf dem Smartphone. Für Physiotherapeuten, Osteopathen, Chiropraktiker, Pilates-Trainer und Personal Trainer.",
  note="Android · iPhone folgt bald · Kein Konto, optionales Backup",
  what_h="Was ist eine Haltungsanalyse per Foto?",
  what=["Die Haltungsanalyse per Foto, auch Fotogrammetrie genannt, hält den Klienten in standardisierten Ansichten fest (von vorn, von der Seite und von hinten) und misst Winkel zwischen anatomischen Punkten wie Tragus, Akromion, Spina iliaca anterior superior (SIAS) und Malleolus. Im Vergleich zur Sichtprüfung vor dem Lotraster entsteht so eine Dokumentation, die sich messen, aufbewahren und bei der Wiederbefundung vergleichen lässt.",
        "Auf Papier, mit Lineal und Winkelmesser auf dem Bild, ist Fotogrammetrie zeitaufwendig. postural.fit erledigt das auf dem Smartphone: Die App setzt die Punkte automatisch, Sie prüfen jeden einzelnen, und die Winkel werden sofort berechnet.",
        "Denken Sie an die Grenzen: Ein Foto ist eine 2D-Projektion, und das Ergebnis hängt von der Kameraposition, der Haltung des Klienten im Moment der Aufnahme und den gesetzten Punkten ab. Die Winkel unterstützen das klinische Denken und die Dokumentation; sie ersetzen weder die körperliche Untersuchung, noch stellen sie eine Diagnose."],
  how_h="So gehen Sie bei der Haltungsanalyse mit postural.fit vor", how_sub="Eine Analyse mit 4 Ansichten dauert wenige Minuten.",
  steps=[("Klient und Einwilligung anlegen", "Name, optional Geschlecht, Größe und Gewicht. Der Klient unterschreibt die Foto-Einwilligung auf dem Bildschirm, und sie wird im Bericht vermerkt."),
         ("Untersuchung wählen und fotografieren", "Schnelltest (nur Seitenansicht), 2, 3 oder 4 Ansichten, dazu Gelenkwinkel, Fersenausrichtung und Fokusbereiche auf der Körperkarte. Der Auslöser wartet, bis das Gerät im Lot ist, und jedes Foto wird sofort gespeichert."),
         ("Anatomische Punkte prüfen", "Die Punkte werden automatisch gesetzt. Zum Anpassen ziehen; orangefarbene Punkte sind Schätzungen und sollten geprüft werden. In der Rückansicht reicht die Wirbelsäule von C7 bis L3."),
         ("Winkel ablesen und Bericht erstellen", "Die Übersicht hebt Winkel jenseits Ihrer Grenzwerte hervor. Der PDF-Bericht enthält die annotierten Fotos mit verpixelten Gesichtern."),
         ("Wiederbefunden und vergleichen", "Stellen Sie zwei Untersuchungen nebeneinander, um Vorher und Nachher zu zeigen, oder verfolgen Sie 3 bis 6 Untersuchungen in Diagrammen.")],
  more_h="Weitere Funktionen der App",
  ang_h="Winkel und Messungen der Analyse", ang_sub="30 Haltungswinkel in der Vorder-, Seiten- und Rückansicht, dazu Gelenkwinkel und Rückfuß.",
  th=("Messung", "Was sie zeigt"),
  rows=[("Kraniovertebraler Winkel (CVA)", "Kopfposition relativ zu C7 in der Seitenansicht; ein kleinerer Wert bedeutet eine stärkere Kopfvorhaltung."),
        ("Kopfneigung und -verschiebung", "Ausrichtung von Augen und Kopf zur Mittellinie, von vorn und von hinten."),
        ("Schulterhöhe", "Höhenunterschied zwischen den Akromien."),
        ("Beckenkippung", "Ausrichtung der SIAS von vorn und Verhältnis von SIAS zu SIPS von der Seite."),
        ("Q-Winkel", "Winkel zwischen der Linie SIAS–Patella und der Linie Patella–Tuberositas tibiae, an jedem Knie."),
        ("Rumpfverschiebungen", "Verschiebung des oberen und mittleren Rumpfes gegenüber dem Becken in der Rückansicht."),
        ("Rückfuß", "Fersenwinkel jedes Fußes, eingeordnet als neutral, Valgus oder Varus."),
        ("Gelenkwinkel aus Fotos", "Schulter, Ellenbogen, Handgelenk, Hüfte, Knie, Sprunggelenk, Halswirbelsäule und Rumpf, mit Bewegungsausmaß.")],
  ang_note="Die Grenzwerte, ab denen ein Winkel hervorgehoben wird, haben Referenzwerte und lassen sich in den Einstellungen anpassen, in jedem Tarif.",
  tips_h="Tipps für Fotos zur Haltungsanalyse", tips_sub="Ein gutes Ergebnis beginnt beim Foto.",
  tips=["Etwa 3 m zwischen Kamera und Klient. Markieren Sie den Platz der Kamera und des Klienten auf dem Boden.",
        "Kamera auf Höhe der Rumpfmitte, am besten auf einem Stativ, parallel zur Wand hinter dem Klienten und mittig ausgerichtet.",
        "Füße hüftbreit und nach vorn gerichtet, Arme locker neben dem Körper, Blick geradeaus. Korrigieren Sie die Haltung nicht.",
        "Kurze Hose und eng anliegendes Oberteil oder Sport-BH, damit Schultern, Taille, Hüften und Knie sichtbar sind. Haare weg von Ohren und Hals.",
        "Eine glatte Wand mit gleichmäßigem Licht. Vermeiden Sie starkes Gegenlicht vom Fenster.",
        "Bei Wiederbefundungen derselbe Raum, dieselbe Aufstellung und dieselbe Kleidung, damit der Vergleich den Klienten zeigt und nicht die Aufstellung."],
  priv_h='Datenschutz und <span class="hl">DSGVO</span>',
  priv_p="Klienten, Fotos und Untersuchungen bleiben auf Ihrem Smartphone. Kein Konto, und das Backup ist optional (standardmäßig aus). Die Foto-Einwilligung wird gespeichert, und Gesichter werden in Berichten und geteilten Bildern verpixelt.",
  pills=["Kein Konto", "Optionales Backup", "Unterschriebene Einwilligung", "Verpixelte Gesichter", "Funktioniert offline"],
  price_h="Kostenlos starten", price_sub="Die kostenlose Version macht bereits die vollständige Haltungsanalyse. Pro hebt die Limits auf und bringt Ihr Logo.",
  price="2,99 US$ pro Monat oder 19,99 US$ pro Jahr, mit 14 Tagen gratis im Jahresabo (lokale Preise variieren je nach Land)",
  faq=[("Stellt postural.fit Diagnosen?", "Nein. Die App misst Winkel anhand von Punkten, die die Fachperson auf dem Foto prüft, und ordnet die Dokumentation. Die klinische Interpretation und jede Behandlungsentscheidung liegen bei der Fachperson. Die App ist kein Medizinprodukt."),
       ("Wie genau sind die Winkel?", "Es sind 2D-Schätzungen, die von Kameraposition, Haltung des Klienten und den geprüften Punkten abhängen. Deshalb führt die App durch die Aufnahme und zeigt an, wenn eine Veränderung zwischen zwei Untersuchungen innerhalb des Messfehlers liegt (etwa 5° für Kopf und Hals und 3° für die übrigen Winkel)."),
       ("Brauche ich Hautmarker?", "Nicht zwingend. Die App setzt die anatomischen Punkte automatisch auf das Foto, und Sie ziehen jeden an die richtige Stelle. Wenn Sie bereits Marker verwenden, helfen sie beim Prüfen der Punkte."),
       ("Funktioniert die App ohne Internet?", "Ja. Die Punkterkennung läuft auf dem Smartphone, und Klienten, Fotos und Untersuchungen bleiben auf dem Gerät. Kein Konto, und das Backup ist optional (standardmäßig aus)."),
       ("Was kostet die App?", "Die kostenlose Version umfasst alle Untersuchungsarten, die Winkel, Gelenkwinkel aus Fotos und den PDF-Bericht für bis zu 3 Klienten. Pro schaltet unbegrenzte Klienten und Vergleiche, Verlaufsdiagramme und Berichte mit Ihrem Praxislogo frei, für {PRICE}."),
       ("Gibt es eine iPhone-Version?", "Die Version für iPhone und iPad kommt bald in den App Store. Derzeit ist die App für Android bei Google Play erhältlich.")],
  faq_h="Häufige Fragen",
  band="Machen Sie Ihre nächste Haltungsanalyse auf dem Smartphone",
  home="Startseite",
),
"it": dict(
  title="App di valutazione posturale con foto per fisioterapisti | postural.fit",
  desc="Fai la valutazione posturale con le foto sul telefono: punti anatomici automatici, 30 angoli (CVA, angolo Q, inclinazione pelvica), prima e dopo e referto PDF. Per fisioterapia, osteopatia, chiropratica e Pilates. Gratis su Android.",
  og_title="App di valutazione posturale con foto | postural.fit",
  og="Punti anatomici automatici, 30 angoli posturali, prima e dopo e referto PDF. Gratis su Android.",
  nav=("Come si fa", "Angoli", "Prezzi", "Domande"),
  h1="App di <em>valutazione posturale</em> con foto",
  lead="Fotografa il cliente, verifica i punti anatomici posizionati per te e ottieni angoli posturali, prima e dopo e referto PDF sul telefono. Per fisioterapisti, osteopati, chiropratici, istruttori di Pilates e personal trainer.",
  note="Android · iPhone in arrivo · Nessun account, backup facoltativo",
  what_h="Cos'è la valutazione posturale con foto",
  what=["La valutazione posturale con foto, detta anche fotogrammetria, registra il cliente in viste standardizzate (di fronte, di lato e da dietro) e misura gli angoli tra punti anatomici come il trago, l'acromion, la spina iliaca anteriore superiore (SIAS) e il malleolo. Rispetto all'osservazione a occhio davanti al posturometro, lascia una documentazione che si può misurare, conservare e confrontare alla rivalutazione.",
        "Fatta su carta, con righello e goniometro sull'immagine, la fotogrammetria richiede tempo. postural.fit fa questo lavoro sul telefono: posiziona i punti automaticamente, ti permette di verificarli uno per uno e calcola subito gli angoli.",
        "Tieni presenti i limiti: la foto è una proiezione in 2D, e il risultato dipende dalla posizione della fotocamera, dalla postura del cliente in quel momento e dai punti segnati. Gli angoli supportano il ragionamento clinico e la documentazione; non sostituiscono l'esame obiettivo né fanno diagnosi."],
  how_h="Come fare la valutazione posturale con postural.fit", how_sub="Una valutazione a 4 viste richiede pochi minuti.",
  steps=[("Registra il cliente e il consenso", "Nome e, se vuoi, sesso, altezza e peso. Il cliente firma il consenso fotografico sullo schermo, ed è riportato nel referto."),
         ("Scegli la valutazione e scatta le foto", "Rapida (solo laterale), a 2, 3 o 4 viste, oltre ad angoli articolari, allineamento del tallone e mappa dei punti di attenzione. Lo scatto attende che il telefono sia in bolla, e ogni foto viene salvata subito."),
         ("Verifica i punti anatomici", "I punti vengono posizionati automaticamente. Trascinali per regolarli; i punti arancioni sono stime da verificare. Nella vista posteriore, la colonna va da C7 a L3."),
         ("Leggi gli angoli e crea il referto", "Il riepilogo evidenzia gli angoli oltre le soglie che imposti. Il referto PDF contiene le foto annotate con i volti pixelati."),
         ("Rivaluta e confronta", "Metti due valutazioni fianco a fianco per mostrare il prima e dopo, oppure segui da 3 a 6 valutazioni nei grafici.")],
  more_h="Altre funzioni dell'app",
  ang_h="Angoli e misure della valutazione", ang_sub="30 angoli posturali nelle viste anteriore, laterali e posteriore, oltre ad angoli articolari e retropiede.",
  th=("Misura", "Cosa mostra"),
  rows=[("Angolo craniovertebrale (CVA)", "Posizione della testa rispetto a C7 nella vista laterale; un valore più basso indica una testa più anteriorizzata."),
        ("Inclinazione e spostamento della testa", "Allineamento degli occhi e della testa rispetto alla linea mediana, di fronte e da dietro."),
        ("Altezza delle spalle", "Differenza di altezza tra gli acromion."),
        ("Inclinazione pelvica", "Allineamento delle SIAS di fronte e rapporto tra SIAS e SIPS di lato."),
        ("Angolo Q", "Angolo tra la linea SIAS–rotula e la linea rotula–tuberosità tibiale, per ogni ginocchio."),
        ("Deviazioni del tronco", "Spostamento del tronco superiore e medio rispetto al bacino, nella vista posteriore."),
        ("Retropiede", "Angolo del tallone di ogni piede, classificato come neutro, valgo o varo."),
        ("Angoli articolari dalle foto", "Spalla, gomito, polso, anca, ginocchio, caviglia, rachide cervicale e tronco, con l'ampiezza di movimento.")],
  ang_note="Le soglie che evidenziano un angolo hanno valori di riferimento, e puoi modificarle in Impostazioni, con qualsiasi piano.",
  tips_h="Consigli per le foto della valutazione posturale", tips_sub="La qualità del risultato parte dalla foto.",
  tips=["Circa 3 m tra fotocamera e cliente. Segna sul pavimento il posto della fotocamera e quello del cliente.",
        "Fotocamera all'altezza di metà tronco, meglio su un treppiede, parallela alla parete dietro il cliente e centrata su di lui.",
        "Piedi alla larghezza delle anche e rivolti in avanti, braccia rilassate lungo i fianchi, sguardo in avanti. Non correggere la postura.",
        "Pantaloncini e maglia aderente o top, perché spalle, vita, anche e ginocchia siano visibili. Capelli lontani da orecchie e collo.",
        "Una parete liscia con luce uniforme. Evita il controluce forte di una finestra.",
        "Stessa stanza, stessa disposizione e stesso abbigliamento alle rivalutazioni, perché il confronto mostri il cliente e non la disposizione."],
  priv_h='Privacy e <span class="hl">GDPR</span>',
  priv_p="Clienti, foto e valutazioni restano sul tuo telefono. Nessun account, e il backup è facoltativo (disattivato per impostazione predefinita). Il consenso fotografico viene registrato, e i volti sono pixelati nei referti e nelle immagini condivise.",
  pills=["Nessun account", "Backup facoltativo", "Consenso firmato", "Volti pixelati", "Funziona offline"],
  price_h="Inizia gratis", price_sub="Il piano gratuito fa già la valutazione posturale completa. Pro toglie i limiti e aggiunge il tuo marchio.",
  price="2,99 US$ al mese o 19,99 US$ all'anno, con 14 giorni di prova gratuita sul piano annuale (i prezzi locali variano in base al paese)",
  faq=[("postural.fit fa diagnosi?", "No. L'app misura angoli a partire da punti che il professionista verifica sulla foto e organizza la documentazione. L'interpretazione clinica e ogni decisione di trattamento spettano al professionista. Non è un dispositivo medico."),
       ("Gli angoli sono precisi?", "Sono stime in 2D che dipendono dalla posizione della fotocamera, dalla postura del cliente e dai punti verificati. Per questo l'app guida l'acquisizione e indica quando una variazione tra due valutazioni rientra nell'errore di misura (circa 5° per testa e collo e 3° per gli altri angoli)."),
       ("Servono marker adesivi sulla pelle?", "Non è obbligatorio. L'app posiziona automaticamente i punti anatomici sulla foto e tu trascini ognuno al posto giusto. Se usi già i marker, aiutano a verificare i punti."),
       ("Funziona senza internet?", "Sì. Il rilevamento dei punti avviene sul telefono, e clienti, foto e valutazioni restano sul dispositivo. Nessun account, e il backup è facoltativo (disattivato per impostazione predefinita)."),
       ("Quanto costa?", "Il piano gratuito include tutti i tipi di valutazione, gli angoli, gli angoli articolari dalle foto e il referto PDF, fino a 3 clienti. Pro sblocca clienti e confronti illimitati, grafici di andamento e referti con il marchio del tuo studio, a {PRICE}."),
       ("C'è una versione per iPhone?", "La versione per iPhone e iPad arriva presto sull'App Store. Oggi l'app è disponibile per Android su Google Play.")],
  faq_h="Domande frequenti",
  band="Fai la tua prossima valutazione posturale sul telefono",
  home="Home",
),
"nl": dict(
  title="Houdingsanalyse-app met foto's voor fysiotherapeuten | postural.fit",
  desc="Doe de houdingsanalyse met foto's op je telefoon: automatische anatomische punten, 30 hoeken (CVA, Q-hoek, bekkenkanteling), voor en na en een pdf-rapport. Voor fysiotherapie, oefentherapie, chiropractie en pilates. Gratis op Android.",
  og_title="Houdingsanalyse-app met foto's | postural.fit",
  og="Automatische anatomische punten, 30 houdingshoeken, voor en na en een pdf-rapport. Gratis op Android.",
  nav=("Werkwijze", "Hoeken", "Prijzen", "Vragen"),
  h1="App voor <em>houdingsanalyse</em> met foto's",
  lead="Fotografeer je cliënt, controleer de anatomische punten die voor je zijn geplaatst en krijg houdingshoeken, voor en na en het pdf-rapport op je telefoon. Voor fysiotherapeuten, oefentherapeuten, chiropractors, pilatesdocenten en personal trainers.",
  note="Android · iPhone volgt binnenkort · Geen account, optionele back-up",
  what_h="Wat is houdingsanalyse met foto's?",
  what=["Houdingsanalyse met foto's, ook fotogrammetrie genoemd, legt de cliënt vast in gestandaardiseerde aanzichten (voor, opzij en achter) en meet hoeken tussen anatomische punten zoals de tragus, het acromion, de spina iliaca anterior superior (SIAS) en de malleolus. Vergeleken met kijken met het blote oog voor een houdingsraster levert dat een vastlegging op die je kunt meten, bewaren en vergelijken bij de hertest.",
        "Op papier, met liniaal en gradenboog op de afbeelding, kost fotogrammetrie tijd. postural.fit doet dat werk op je telefoon: de app plaatst de punten automatisch, laat je elk punt controleren en berekent de hoeken meteen.",
        "Houd rekening met de grenzen: een foto is een 2D-projectie, en het resultaat hangt af van de camerapositie, de houding van de cliënt op dat moment en de geplaatste punten. De hoeken ondersteunen het klinisch redeneren en de verslaglegging; ze vervangen het lichamelijk onderzoek niet en stellen geen diagnose."],
  how_h="Zo doe je een houdingsanalyse in postural.fit", how_sub="Een analyse met 4 aanzichten duurt een paar minuten.",
  steps=[("Maak de cliënt aan en leg de toestemming vast", "Naam, en optioneel geslacht, lengte en gewicht. De cliënt tekent de fototoestemming op het scherm, en die wordt op het rapport vermeld."),
         ("Kies het onderzoek en maak de foto's", "Sneltest (alleen zijaanzicht), 2, 3 of 4 aanzichten, plus gewrichtshoeken, hieluitlijning en een kaart met aandachtspunten. De sluiter wacht tot de telefoon waterpas is, en elke foto wordt direct opgeslagen."),
         ("Controleer de anatomische punten", "De punten worden automatisch geplaatst. Sleep om ze bij te stellen; oranje punten zijn schattingen die je moet controleren. In het achteraanzicht loopt de wervelkolom van C7 tot L3."),
         ("Lees de hoeken en maak het rapport", "Het overzicht markeert hoeken boven de grenswaarden die je instelt. Het pdf-rapport bevat de geannoteerde foto's met gepixelde gezichten."),
         ("Hertest en vergelijk", "Zet twee onderzoeken naast elkaar om voor en na te laten zien, of volg 3 tot 6 onderzoeken in grafieken.")],
  more_h="Meer in de app",
  ang_h="Hoeken en metingen van de analyse", ang_sub="30 houdingshoeken in het voor-, zij- en achteraanzicht, plus gewrichtshoeken en achtervoet.",
  th=("Meting", "Wat het laat zien"),
  rows=[("Craniovertebrale hoek (CVA)", "Stand van het hoofd ten opzichte van C7 in het zijaanzicht; een kleinere waarde betekent een meer naar voren staand hoofd."),
        ("Hoofdkanteling en -verschuiving", "Uitlijning van ogen en hoofd ten opzichte van de middellijn, van voren en van achteren."),
        ("Schouderhoogte", "Hoogteverschil tussen de acromia."),
        ("Bekkenkanteling", "Uitlijning van de SIAS van voren, en verhouding tussen SIAS en SIPS van opzij."),
        ("Q-hoek", "Hoek tussen de lijn SIAS–patella en de lijn patella–tuberositas tibiae, bij elke knie."),
        ("Rompverschuivingen", "Verschuiving van de boven- en middenromp ten opzichte van het bekken, in het achteraanzicht."),
        ("Achtervoet", "Hielhoek van elke voet, ingedeeld als neutraal, valgus of varus."),
        ("Gewrichtshoeken uit foto's", "Schouder, elleboog, pols, heup, knie, enkel, nek en romp, met bewegingsuitslag.")],
  ang_note="De grenswaarden waarboven een hoek wordt gemarkeerd hebben referentiewaarden, en je past ze aan bij Instellingen, bij elk abonnement.",
  tips_h="Tips voor foto's bij een houdingsanalyse", tips_sub="Een goed resultaat begint bij de foto.",
  tips=["Ongeveer 3 m tussen camera en cliënt. Markeer op de vloer de plek van de camera en die van de cliënt.",
        "Camera op halve romphoogte, liefst op een statief, evenwijdig aan de muur achter de cliënt en op de cliënt gericht.",
        "Voeten op heupbreedte en naar voren gericht, armen ontspannen langs het lichaam, blik recht vooruit. Corrigeer de houding niet.",
        "Korte broek en een aansluitend shirt of sporttop, zodat schouders, taille, heupen en knieën zichtbaar zijn. Haar weg van oren en nek.",
        "Een effen muur met gelijkmatig licht. Vermijd sterk tegenlicht van een raam.",
        "Bij een hertest dezelfde ruimte, opstelling en kleding, zodat de vergelijking de cliënt laat zien en niet de opstelling."],
  priv_h='Privacy en <span class="hl">AVG</span>',
  priv_p="Cliënten, foto's en onderzoeken blijven op je telefoon. Geen account, en de back-up is optioneel (standaard uit). De fototoestemming wordt vastgelegd, en gezichten worden gepixeld op rapporten en gedeelde afbeeldingen.",
  pills=["Geen account", "Optionele back-up", "Getekende toestemming", "Gepixelde gezichten", "Werkt offline"],
  price_h="Begin gratis", price_sub="Het gratis abonnement doet al de volledige houdingsanalyse. Pro haalt de limieten weg en voegt je logo toe.",
  price="US$ 2,99 per maand of US$ 19,99 per jaar, met 14 dagen gratis proberen bij het jaarabonnement (lokale prijzen verschillen per land)",
  faq=[("Stelt postural.fit een diagnose?", "Nee. De app meet hoeken op basis van punten die de professional op de foto controleert, en ordent de verslaglegging. De klinische interpretatie en elke behandelbeslissing liggen bij de professional. Het is geen medisch hulpmiddel."),
       ("Hoe nauwkeurig zijn de hoeken?", "Het zijn 2D-schattingen die afhangen van de camerapositie, de houding van de cliënt en de gecontroleerde punten. Daarom begeleidt de app de opname en laat hij zien wanneer een verandering tussen twee onderzoeken binnen de meetfout valt (ongeveer 5° voor hoofd en nek en 3° voor de andere hoeken)."),
       ("Heb ik huidmarkers nodig?", "Dat hoeft niet. De app plaatst de anatomische punten automatisch op de foto en jij sleept elk punt naar de juiste plek. Gebruik je al markers, dan helpen ze bij het controleren van de punten."),
       ("Werkt het zonder internet?", "Ja. De puntdetectie draait op de telefoon, en cliënten, foto's en onderzoeken blijven op het toestel. Geen account, en de back-up is optioneel (standaard uit)."),
       ("Wat kost het?", "Het gratis abonnement bevat alle onderzoekstypen, de hoeken, gewrichtshoeken uit foto's en het pdf-rapport, voor maximaal 3 cliënten. Pro ontgrendelt onbeperkt cliënten en vergelijkingen, verloopgrafieken en rapporten met het logo van je praktijk, voor {PRICE}."),
       ("Is er een iPhone-versie?", "De versie voor iPhone en iPad komt binnenkort in de App Store. Nu is de app beschikbaar voor Android op Google Play.")],
  faq_h="Veelgestelde vragen",
  band="Doe je volgende houdingsanalyse op je telefoon",
  home="Home",
),
"pl": dict(
  title="Aplikacja do oceny postawy ze zdjęć dla fizjoterapeutów | postural.fit",
  desc="Oceniaj postawę na zdjęciach w telefonie: automatyczne punkty anatomiczne, 30 kątów (CVA, kąt Q, pochylenie miednicy), przed i po oraz raport PDF. Dla fizjoterapii, osteopatii, chiropraktyki i pilatesu. Za darmo na Androida.",
  og_title="Aplikacja do oceny postawy ze zdjęć | postural.fit",
  og="Automatyczne punkty anatomiczne, 30 kątów postawy, przed i po oraz raport PDF. Za darmo na Androida.",
  nav=("Jak to zrobić", "Kąty", "Ceny", "Pytania"),
  h1="Aplikacja do <em>oceny postawy</em> ze zdjęć",
  lead="Zrób zdjęcie klientowi, sprawdź automatycznie rozmieszczone punkty anatomiczne i otrzymaj kąty postawy, porównanie przed i po oraz raport PDF w telefonie. Dla fizjoterapeutów, osteopatów, chiropraktyków, instruktorów pilatesu i trenerów personalnych.",
  note="Android · iPhone wkrótce · Bez konta, opcjonalna kopia zapasowa",
  what_h="Czym jest ocena postawy na podstawie zdjęć",
  what=["Ocena postawy na podstawie zdjęć, nazywana też fotogrametrią, rejestruje klienta w standardowych widokach (z przodu, z boku i z tyłu) i mierzy kąty między punktami anatomicznymi, takimi jak skrawek ucha, wyrostek barkowy, kolec biodrowy przedni górny (SIAS) i kostka. W porównaniu z oceną na oko przed planszą posturograficzną pozostawia dokumentację, którą można zmierzyć, przechowywać i porównać przy kolejnej ocenie.",
        "Wykonywana na papierze, z linijką i kątomierzem na zdjęciu, fotogrametria zajmuje czas. postural.fit robi to w telefonie: rozmieszcza punkty automatycznie, pozwala sprawdzić każdy z nich i od razu oblicza kąty.",
        "Pamiętaj o ograniczeniach: zdjęcie to rzut 2D, a wynik zależy od ustawienia aparatu, postawy klienta w danej chwili i zaznaczonych punktów. Kąty wspierają rozumowanie kliniczne i dokumentację; nie zastępują badania fizykalnego i nie stanowią diagnozy."],
  how_h="Jak przeprowadzić ocenę postawy w postural.fit", how_sub="Ocena w 4 widokach trwa kilka minut.",
  steps=[("Dodaj klienta i jego zgodę", "Imię i nazwisko oraz opcjonalnie płeć, wzrost i wagę. Klient podpisuje zgodę na zdjęcia na ekranie, a jest ona odnotowana w raporcie."),
         ("Wybierz badanie i zrób zdjęcia", "Szybkie (tylko z boku), w 2, 3 lub 4 widokach, a także kąty stawowe, ustawienie pięty i mapa obszarów uwagi. Migawka czeka, aż telefon będzie wypoziomowany, a każde zdjęcie zapisuje się od razu."),
         ("Sprawdź punkty anatomiczne", "Punkty są rozmieszczane automatycznie. Przeciągnij, aby je poprawić; pomarańczowe punkty to wartości szacunkowe do sprawdzenia. W widoku z tyłu kręgosłup obejmuje odcinek od C7 do L3."),
         ("Odczytaj kąty i utwórz raport", "Podsumowanie wyróżnia kąty powyżej ustawionych przez Ciebie progów. Raport PDF zawiera opisane zdjęcia z rozmytymi twarzami."),
         ("Oceń ponownie i porównaj", "Ustaw dwa badania obok siebie, aby pokazać przed i po, lub śledź od 3 do 6 badań na wykresach.")],
  more_h="Więcej w aplikacji",
  ang_h="Kąty i pomiary oceny", ang_sub="30 kątów postawy w widokach z przodu, z boku i z tyłu, a także kąty stawowe i tyłostopie.",
  th=("Pomiar", "Co pokazuje"),
  rows=[("Kąt czaszkowo-kręgowy (CVA)", "Położenie głowy względem C7 w widoku z boku; mniejsza wartość oznacza głowę bardziej wysuniętą do przodu."),
        ("Pochylenie i przesunięcie głowy", "Ustawienie oczu i głowy względem linii środkowej, z przodu i z tyłu."),
        ("Wysokość barków", "Różnica wysokości między wyrostkami barkowymi."),
        ("Pochylenie miednicy", "Ustawienie kolców SIAS z przodu oraz relacja SIAS do SIPS z boku."),
        ("Kąt Q", "Kąt między linią SIAS–rzepka a linią rzepka–guzowatość piszczeli, dla każdego kolana."),
        ("Przesunięcia tułowia", "Przesunięcie górnej i środkowej części tułowia względem miednicy w widoku z tyłu."),
        ("Tyłostopie", "Kąt pięty każdej stopy, klasyfikowany jako neutralny, koślawy lub szpotawy."),
        ("Kąty stawowe ze zdjęć", "Bark, łokieć, nadgarstek, biodro, kolano, staw skokowy, odcinek szyjny i tułów, z zakresem ruchu.")],
  ang_note="Progi, powyżej których kąt jest wyróżniany, mają wartości referencyjne i możesz je zmienić w Ustawieniach, w każdej wersji.",
  tips_h="Wskazówki do zdjęć do oceny postawy", tips_sub="Dobry wynik zaczyna się od zdjęcia.",
  tips=["Około 3 m między aparatem a klientem. Zaznacz na podłodze miejsce aparatu i klienta.",
        "Aparat na wysokości połowy tułowia, najlepiej na statywie, równolegle do ściany za klientem i na jego środku.",
        "Stopy na szerokość bioder, skierowane do przodu, ręce swobodnie wzdłuż ciała, wzrok przed siebie. Nie poprawiaj postawy.",
        "Krótkie spodenki i obcisła koszulka lub top, aby barki, talia, biodra i kolana były widoczne. Włosy z dala od uszu i szyi.",
        "Gładka ściana i równomierne światło. Unikaj mocnego światła z okna za klientem.",
        "Przy kolejnych ocenach to samo pomieszczenie, ustawienie i strój, aby porównanie pokazywało klienta, a nie ustawienie."],
  priv_h='Prywatność i <span class="hl">RODO</span>',
  priv_p="Klienci, zdjęcia i badania pozostają w Twoim telefonie. Bez konta, a kopia zapasowa jest opcjonalna (domyślnie wyłączona). Zgoda na zdjęcia jest zapisywana, a twarze są rozmywane w raportach i udostępnianych obrazach.",
  pills=["Bez konta", "Opcjonalna kopia zapasowa", "Podpisana zgoda", "Rozmyte twarze", "Działa offline"],
  price_h="Zacznij za darmo", price_sub="Wersja darmowa wykonuje już pełną ocenę postawy. Pro znosi limity i dodaje Twoją markę.",
  price="11,99 zł miesięcznie lub 79,99 zł rocznie, z 14-dniowym okresem próbnym w planie rocznym",
  faq=[("Czy postural.fit stawia diagnozę?", "Nie. Aplikacja mierzy kąty na podstawie punktów, które specjalista sprawdza na zdjęciu, i porządkuje dokumentację. Interpretacja kliniczna i każda decyzja o leczeniu należą do specjalisty. To nie jest wyrób medyczny."),
       ("Czy kąty są dokładne?", "To szacunki 2D zależne od ustawienia aparatu, postawy klienta i sprawdzonych punktów. Dlatego aplikacja prowadzi przez wykonanie zdjęć i pokazuje, kiedy zmiana między badaniami mieści się w błędzie pomiaru (około 5° dla głowy i szyi oraz 3° dla pozostałych kątów)."),
       ("Czy potrzebuję markerów naklejanych na skórę?", "Nie jest to konieczne. Aplikacja automatycznie umieszcza punkty anatomiczne na zdjęciu, a Ty przeciągasz każdy na właściwe miejsce. Jeśli już używasz markerów, pomagają sprawdzić punkty."),
       ("Czy działa bez internetu?", "Tak. Wykrywanie punktów działa w telefonie, a klienci, zdjęcia i badania pozostają na urządzeniu. Bez konta, a kopia zapasowa jest opcjonalna (domyślnie wyłączona)."),
       ("Ile to kosztuje?", "Wersja darmowa obejmuje wszystkie typy badań, kąty, kąty stawowe ze zdjęć i raport PDF, dla maksymalnie 3 klientów. Pro odblokowuje nielimitowanych klientów i porównania, wykresy trendu oraz raporty z logo gabinetu, za {PRICE}."),
       ("Czy jest wersja na iPhone'a?", "Wersja na iPhone'a i iPada wkrótce pojawi się w App Store. Obecnie aplikacja jest dostępna na Androida w Google Play.")],
  faq_h="Najczęstsze pytania",
  band="Wykonaj następną ocenę postawy w telefonie",
  home="Strona główna",
),
}


def page(l, home_t):
    g, h = G[l], home_t
    up = "../" * PATH[l].count("/")
    home_url = up + ("" if l == "en" else f"{l}/")
    play = f"{PLAY}&amp;hl={l}&amp;referrer=utm_source%3Dsite%26utm_medium%3Dguide_{l}"
    faq = [(q, a.replace("{PRICE}", g["price"])) for q, a in g["faq"]]
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{PATH[k]}">' for k in ORDER)
    langs = "".join(f'<a href="{up}{PATH[k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == l else "") + f">{NAMES[k]}</a>" for k in ORDER)
    app_ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "postural.fit", "sameAs": _lang.social_urls(l),
                         "operatingSystem": "Android", "applicationCategory": "HealthApplication", "inLanguage": l,
                         "description": g["og"], "url": SITE + PATH[l], "downloadUrl": PLAY,
                         "offers": {"@type": "Offer", "price": "0", "priceCurrency": CURRENCY.get(l, "USD")}}, ensure_ascii=False, indent=2)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
                        ensure_ascii=False, indent=2)
    what = "\n".join(f"    <p>{p}</p>" for p in g["what"])
    steps = "\n".join(f"      <li><div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in g["steps"])
    gallery = "\n".join(f'      <img src="{up}shots/{l}/{n}.jpg" alt="{a}" loading="lazy">' for n, a in zip(["01", "02", "03", "05", "06", "08"], h["alts"]))
    cards = "\n".join(f'      <div class="card"><div class="ico">{ICONS[i]}</div><h3>{g.get("card_titles", {}).get(i, h["cards"][i][0])}</h3>\n        <p>{h["cards"][i][1]}</p></div>' for i in CARDS)
    rows = "\n".join(f"          <tr><td>{a}</td><td>{b}</td></tr>" for a, b in g["rows"])
    tips = "\n".join(f"      <li>{t}</li>" for t in g["tips"])
    pills = "".join(f"<span>{p}</span>" for p in g["pills"])
    li = lambda xs: "\n".join(f"          <li>{x}</li>" for x in xs)
    faqs = "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    f1, _, f3 = h["foot"]
    head_js = _lang.redirect({k: up + PATH[k] for k in ORDER if k != "en"}) + "\n" if l == "en" else ""
    # The 5-angles article exists in en/pt/es only.
    more = (f'\n    <p class="sub" style="font-size:.92rem"><a href="{up}{_build_angles.PATH[l]}">{_build_angles.A[l]["h1"].replace("<em>", "").replace("</em>", "")} →</a></p>'
            if l in _build_angles.PATH else "")
    return f"""<!doctype html>
<html lang="{"pt-BR" if l == "pt" else l}">
<head>
<meta charset="utf-8">
{head_js}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{g["title"]}</title>
<meta name="description" content="{g["desc"]}">
<link rel="canonical" href="{SITE}{PATH[l]}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{PATH["en"]}">
<meta name="theme-color" content="#0B1F2A">
<meta property="og:type" content="website">
<meta property="og:title" content="{g["og_title"]}">
<meta property="og:description" content="{g["og"]}">
<meta property="og:url" content="{SITE}{PATH[l]}">
<meta property="og:image" content="{SITE}shots/{l}/01.jpg">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
{STYLE}
<script type="application/ld+json">
{app_ld}
</script>
<script type="application/ld+json">
{faq_ld}
</script>
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav>
      <a class="brand" href="{home_url or "./"}"><img src="{up}mark.png" alt=""><span>postural<b>.</b>fit</span></a>
      <div class="links"><a href="#how">{g["nav"][0]}</a><a href="#angles">{g["nav"][1]}</a><a href="#pricing">{g["nav"][2]}</a><a href="#faq">{g["nav"][3]}</a></div>
      <details class="lang"><summary aria-label="Language">🌐 {l.upper()}</summary><div>{langs}</div></details>
    </nav>
    <h1>{g["h1"]}</h1>
    <p class="lead">{g["lead"]}</p>
    <a class="cta" href="{play}">{h["cta"]}</a>
    <p class="note">{g["note"]}</p>
    <div class="phones">
      <img src="{up}shots/{l}/01.jpg" alt="{h["alts"][0]}" width="240" height="427">
      <img src="{up}shots/{l}/05.jpg" alt="{h["alts"][3]}" width="240" height="427">
    </div>
  </div>
</header>
<div class="spacer"></div>

<section id="what">
  <div class="wrap prose">
    <h2>{g["what_h"]}</h2>
{what}
  </div>
</section>

<section id="how" style="padding-top:0">
  <div class="wrap">
    <h2>{g["how_h"]}</h2>
    <p class="sub">{g["how_sub"]}</p>
    <ol class="steps">
{steps}
    </ol>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="gallery six">
{gallery}
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <h2>{g["more_h"]}</h2>
    <div class="features">
{cards}
    </div>
  </div>
</section>

<section id="angles">
  <div class="wrap">
    <h2>{g["ang_h"]}</h2>
    <p class="sub">{g["ang_sub"]}</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th>{g["th"][0]}</th><th>{g["th"][1]}</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
    </div>
    <p class="sub" style="margin-top:16px;font-size:.92rem">{g["ang_note"]}</p>{more}
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <h2>{g["tips_h"]}</h2>
    <p class="sub">{g["tips_sub"]}</p>
    <ul class="check">
{tips}
    </ul>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="privacy">
      <h2>{g["priv_h"]}</h2>
      <p>{g["priv_p"]}</p>
      <div class="pills">{pills}</div>
      <p style="margin-top:20px"><a href="{up}{_build_legal.PRIV[l]}" style="color:var(--lime)">{h["priv_link"]}</a></p>
    </div>
  </div>
</section>

<section id="pricing">
  <div class="wrap center">
    <h2>{g["price_h"]}</h2>
    <p class="sub">{g["price_sub"]}</p>
    <div class="plans">
      <div class="plan">
        <h3>{h["free"][0]}</h3>
        <div class="price">{h["free"][1]}</div>
        <ul>
{li(h["free"][2])}
        </ul>
      </div>
      <div class="plan pro">
        <h3>Pro</h3>
        <div class="price">{h["pro"][0]}</div>
        <p style="color:var(--muted)">{h["pro"][1]}</p>
        <ul>
{li(h["pro"][2])}
        </ul>
      </div>
    </div>
    <p class="sub" style="margin-top:16px;font-size:.9rem">{h["price_note"]} <a href="{up}{UNI_PATH[l]}">{h["uni"][0]}</a>.</p>
  </div>
</section>

<section id="faq" style="padding-top:0">
  <div class="wrap">
    <h2>{g["faq_h"]}</h2>
    <div class="faq">
{faqs}
    </div>
  </div>
</section>

<section class="cta-band" style="padding-top:0">
  <div class="wrap">
    <h2>{g["band"]}</h2>
    <a class="cta" href="{play}">{h["cta"]}</a>
  </div>
</section>

<section style="padding-top:0">
  <p class="disclaimer wrap">{h["disclaimer"]}</p>
</section>

<footer>
  <div class="wrap">
    <span>© 2026 postural<span class="dot">.</span>fit</span>
    <span>
      <a href="{home_url or "./"}">{g["home"]}</a>
      <a href="{up}{_build_legal.PRIV[l]}">{f1}</a>
      <a href="{up}{_build_legal.SUP[l]}">{f3}</a>
      <a href="{up}{UNI_PATH[l]}">{h["uni"][0]}</a>
    </span>
  </div>
  <div class="wrap langs">{langs}</div>
  <div class="wrap langs">{_lang.social(l)}</div>
</footer>
{_lang.REMEMBER}
</body>
</html>
"""


def build(home_t):
    for l in ORDER:
        out = ROOT / PATH[l] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(l, home_t[l]))
        print("wrote", out.relative_to(ROOT))
