#!/usr/bin/env python3
"""Privacy policy and support pages in the 8 app languages. English is privacy/ and support/ (the store listings link
there); the others are <lang>/privacy/ and <lang>/support/, and say the English policy prevails. Run by _build.py."""
from pathlib import Path

import _lang

ROOT = Path(__file__).parent
SITE = "https://mjoselli.github.io/postural-fit/"
ORDER = ["en", "pt", "es", "fr", "de", "it", "nl", "pl"]
NAMES = {"en": "English", "pt": "Português", "es": "Español", "fr": "Français", "de": "Deutsch", "it": "Italiano",
         "nl": "Nederlands", "pl": "Polski"}
BASE = {l: ("" if l == "en" else f"{l}/") for l in ORDER}
PRIV = {l: BASE[l] + "privacy/" for l in ORDER}
SUP = {l: BASE[l] + "support/" for l in ORDER}
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
LINKS = {
    "{ML}": 'href="https://developers.google.com/ml-kit/terms"', "{GPRIV}": 'href="https://policies.google.com/privacy"',
    "{APRIV}": 'href="https://www.apple.com/legal/privacy/"', "{ISSUES}": 'href="https://github.com/mjoselli/postural-fit/issues"',
    "{MAIL}": 'href="mailto:mejoselli@gmail.com"', "{AGUIDE}": 'href="https://support.apple.com/en-us/118428"',
    "{AREFUND}": 'href="https://reportaproblem.apple.com"',
}
MAIL = "mejoselli@gmail.com"

T = {
"en": dict(
  nav=("Features", "Pricing", "Privacy"), home="Home", terms="Terms of Use", support_l="Support", privacy_l="Privacy",
  p_title="Privacy Policy", p_h1="Privacy <em>Policy</em>", p_lead="Your clients' data stays on your device unless you back it up. We never see it.",
  updated="<strong>Last updated:</strong> December 24, 2026", note="",
  privacy=[
    ("Data we collect", ["Only what you choose to send: an answer in the optional feedback form, or a university code you enter on Android (see below for both). postural.fit has no account, no sign-in, no analytics, no advertising and no tracking. The app never sends your clients' data, photos, videos or exam results to us, and sends them to no third party unless you turn on the optional Google backup on Android (see below).",
                         "On Android, the on-device Google ML Kit libraries the app uses may send Google limited diagnostic information (such as the device model, app and library versions, performance and errors) to keep them working. This never includes photos, videos, client data or exam results. See <a {ML}>ML Kit's terms</a>."]),
    ("Feedback form", ["In Settings, \"What's missing in the app?\" lets you send us a written answer. Only if you tap Send, the app sends your answer together with the platform (iOS or Android), the app version and the app language to a Google Form that we own. Nothing else is sent: no client data, photos, videos, exam results, device identifiers or contact details, and the answer is not linked to you or your device. Please don't write personal or client information in it.",
                       "Google Forms stores the answers for us, under <a {GPRIV}>Google's Privacy Policy</a>. We read them only to improve the app and don't share them. To have an answer deleted, email us with its text.",
                       "Sending an answer turns on Pro free for 30 days, once; the end date is kept only on your device."]),
    ("University programme", ["When you enter a university code on Android, the app sends us the code and a random identifier created only for this, so we can check that the code is valid and that nobody else has used it. No client data, photos, videos or exam results go with them. The code is personal, so we can tell that yours was used.",
        "Google Firestore stores the code, the identifier and the date of use for us, on servers in Brazil, under <a {GPRIV}>Google's Privacy Policy</a>. We use them only to run the programme and delete them on request. The end date of the free year is kept only on your device. On iPhone and iPad, codes are issued and checked by Apple.",
        "If you request a code through our request form (Google Forms), we use the name, email, institution and course you give only to send you the code and to run the programme, and delete them on request."]),
    ("Data stored on your device", ["Client records (name, sex and, optionally, height, weight and birth date), exam photos and videos, landmarks, pain diagrams, signed consent, settings and generated reports are stored on your device, inside the app. On iPhone and iPad, the number of clients created on the free plan is kept in the device's Keychain; on Android, it is kept in the app's private storage.",
                                    "On iPhone and iPad, your device's own backups (iCloud or computer) may include this data, under Apple's terms. On Android, the app has an optional backup, off by default. If you turn it on in Settings, client records, exams, measurements, signed consent and settings go to the Google backup of your own Google account, encrypted end to end, under <a {GPRIV}>Google's Privacy Policy</a>. Photos and videos are not included, and we have no access to the backup. Records you delete in the app leave it with the next backup, and turning it off makes the next backup replace the saved copy with an empty one.",
"When you set up a new Android phone by copying directly from the old one, Android may copy all of the app's data, photos and videos included, from phone to phone, even with the backup off.",
"Deleting a client, an exam or the app removes that data from the device.",
                                    "You are responsible for the client data you enter and for obtaining your clients' consent."]),
    ("Camera, photos and videos", ["The camera is used only to photograph a client's posture and, on Android, to film their movement. Photos and videos you import (through the system photo picker on Android) are copied into the app; the app cannot see the rest of your photo library.",
                                   "On Android, movement videos are recorded with your phone's camera app and saved inside postural.fit with any sound they contain. The app does not use the sound."]),
    ("On-device processing", ["Landmark detection uses Apple's Vision framework, and the optional findings summary uses Apple Intelligence's on-device model. Both run entirely on your device.",
                              "On Android, landmark detection, background removal and face detection use Google ML Kit, which also runs entirely on your device; photos and videos are never uploaded."]),
    ("Sharing and export", ["Reports, images and data exports leave the app only when you share them yourself, to the destination you choose. Faces are pixelated on shared PDFs and images by default, and always on the before-and-after image made for Instagram. Data exports replace client names with a patient code.",
        "On Android, you can also share a movement video. The app makes a copy with the points drawn on it and no sound, and pixelates the client's face by default (you can change this in Settings). Other people in the video are not pixelated, so check it before you share it."]),
    ("Purchases", ["Subscriptions are processed by Apple through the App Store. We receive no payment details. See <a {APRIV}>Apple's Privacy Policy</a>.",
                   "On Android, subscriptions are processed by Google through Google Play, and we receive no payment details. See <a {GPRIV}>Google's Privacy Policy</a>."]),
    ("Children", ["The app is meant for health and fitness professionals and is not directed at children."]),
    ("Changes", ["If this policy changes, the new version will be posted on this page with a new date."]),
    ("Contact", [f"Questions? Email <a {{MAIL}}>{MAIL}</a> or <a {{ISSUES}}>open an issue</a>."]),
  ],
  s_title="Support", s_lead="Questions, bugs or ideas? We're here to help.",
  support=[
    ("Contact", [f"<a {{ISSUES}}>Open an issue</a> on GitHub, or email <a {{MAIL}}>{MAIL}</a>. Tell us your device, Android or iOS version and what happened. Please don't include client names, photos or other personal data."]),
    ("Restoring Pro", ["On Android, Pro comes back on its own: open the app on a phone signed in to Google Play with the same Google account you used to subscribe.",
                       "On iPhone and iPad, open the Pro screen and tap <strong>Restore Purchases</strong>, signed in with the same Apple Account you used to subscribe."]),
    ("Managing or cancelling your subscription", ["On Android, open <strong>Settings › Manage subscription</strong> in the app, or the Google Play app › your profile › <strong>Payments &amp; subscriptions › Subscriptions</strong>. For refunds, see <a {GREFUND}>Google Play's refund page</a>.",
                                                  "On iPhone and iPad, go to <strong>Settings › your name › Subscriptions</strong>, or see <a {AGUIDE}>Apple's guide</a>. For refunds, use <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("University code and free month", ["Physical therapy students and teachers can request a personal code for a year of Pro: see the <a {UNI}>university programme</a>. On Android, enter it in <strong>Settings › Upgrade to Pro › I have a university code</strong>.",
                                        "Answering \"What's missing in the app?\" in Settings turns on Pro for a month, once."]),
    ("Moving to a new phone", ["On Android, turn on the backup in the app's Settings before you switch: client records, exams and measurements come back when you install the app on the new phone with the same Google account. It needs a screen lock and Google backup turned on in Android's settings. Photos and videos are not in that backup, so share the reports you need as PDFs too.",
                               "On iPhone and iPad, the data moves with your iCloud or computer backup when you restore it to a new device. Deleting the app deletes the data."]),
    ("Landmarks look wrong", ["Automatic points are a starting point. Use good light, a plain background and a full-body photo with the camera level, then drag any point to the right spot before reading the measurements."]),
    ("Privacy", ["Your clients' data never leaves your device unless you share it or turn on backup. See the <a {PRIV}>privacy policy</a>."]),
  ],
),
"pt": dict(
  nav=("Recursos", "Preços", "Privacidade"), home="Página inicial", terms="Termos de uso", support_l="Suporte", privacy_l="Privacidade",
  p_title="Política de Privacidade", p_h1="Política de <em>Privacidade</em>", p_lead="Os dados dos seus clientes ficam no seu aparelho, a menos que você faça backup. Nós nunca os vemos.",
  updated="<strong>Última atualização:</strong> 24 de dezembro de 2026",
  note="Esta é uma tradução. Se houver alguma diferença, vale a <a {EN}>versão em inglês</a>.",
  privacy=[
    ("Dados que coletamos", ["Só o que você decidir enviar: uma resposta no formulário opcional de opinião ou um código universitário digitado no Android (veja os dois abaixo). O postural.fit não tem conta, login, analytics, publicidade nem rastreamento. O app nunca envia os dados dos seus clientes, fotos, vídeos ou resultados de exames para nós, nem para terceiros, a menos que você ligue o backup opcional do Google no Android (veja abaixo).",
                             "No Android, as bibliotecas Google ML Kit que o app usa no aparelho podem enviar ao Google informações de diagnóstico limitadas (como o modelo do aparelho, as versões do app e das bibliotecas, desempenho e erros) para continuarem funcionando. Isso nunca inclui fotos, vídeos, dados de clientes ou resultados de exames. Veja os <a {ML}>termos do ML Kit</a>."]),
    ("Formulário de opinião", ["Nos Ajustes, \"O que falta no app?\" permite nos enviar uma resposta por escrito. Só se você tocar em Enviar, o app manda a sua resposta junto com a plataforma (iOS ou Android), a versão do app e o idioma do app para um Formulário Google nosso. Nada mais é enviado: nenhum dado de cliente, foto, vídeo, resultado de exame, identificador do aparelho ou dado de contato, e a resposta não fica ligada a você nem ao seu aparelho. Não escreva nela informações pessoais ou de clientes.",
                               "O Google Forms guarda as respostas para nós, sob a <a {GPRIV}>Política de Privacidade do Google</a>. Nós as lemos só para melhorar o app e não as compartilhamos. Para apagar uma resposta, mande-nos um e-mail com o texto dela.",
                               "Enviar uma resposta ativa o Pro grátis por 30 dias, uma única vez; a data de término fica guardada só no seu aparelho."]),
    ("Programa universitário", ["Quando você digita um código universitário no Android, o app nos envia o código e um identificador aleatório criado só para isso, para conferirmos se o código é válido e se ninguém mais o usou. Nenhum dado de cliente, foto, vídeo ou resultado de exame vai junto. O código é pessoal, então conseguimos saber que o seu foi usado.",
        "O Google Firestore guarda para nós o código, o identificador e a data de uso, em servidores no Brasil, conforme a <a {GPRIV}>Política de Privacidade do Google</a>. Usamos esses dados só para administrar o programa e os apagamos quando você pedir. A data de término do ano grátis fica guardada só no seu aparelho. No iPhone e no iPad, os códigos são emitidos e verificados pela Apple.",
        "Se você pedir um código pelo nosso formulário de pedido (Google Forms), usamos o nome, o e-mail, a instituição e o curso informados só para enviar o código e administrar o programa, e os apagamos quando você pedir."]),
    ("Dados guardados no seu aparelho", ["Os cadastros de clientes (nome, sexo e, opcionalmente, altura, peso e data de nascimento), as fotos e os vídeos dos exames, os pontos anatômicos, os diagramas de dor, o consentimento de imagem assinado, os ajustes e os relatórios gerados ficam guardados no seu aparelho, dentro do app. No iPhone e no iPad, o número de clientes criados no plano gratuito fica nas Chaves (Keychain) do aparelho; no Android, fica no armazenamento privado do app.",
                                         "No iPhone e no iPad, os backups do próprio aparelho (iCloud ou computador) podem incluir esses dados, sob os termos da Apple. No Android, o app tem um backup opcional, desligado por padrão. Se você o ligar nos Ajustes, os cadastros de clientes, os exames, as medidas, o consentimento assinado e os ajustes vão para o backup do Google da sua própria conta, com criptografia de ponta a ponta, sob a <a {GPRIV}>Política de Privacidade do Google</a>. Fotos e vídeos não entram, e nós não temos acesso ao backup. Os registros que você apagar no app saem dele no backup seguinte, e desligar a opção faz o próximo backup trocar a cópia salva por uma vazia.",
"Ao configurar um aparelho Android novo copiando direto do antigo, o Android pode copiar todos os dados do app, fotos e vídeos incluídos, de um aparelho para o outro, mesmo com o backup desligado.",
"Apagar um cliente, um exame ou o app remove esses dados do aparelho.",
                                         "Você é responsável pelos dados de clientes que inserir e por obter o consentimento dos seus clientes."]),
    ("Câmera, fotos e vídeos", ["A câmera é usada só para fotografar a postura de um cliente e, no Android, para filmar o movimento dele. As fotos e os vídeos que você importa (pelo seletor de fotos do sistema, no Android) são copiados para o app; o app não vê o resto da sua galeria.",
                                "No Android, os vídeos de movimento são gravados com o app de câmera do celular e salvos dentro do postural.fit com o som que tiverem. O app não usa o som."]),
    ("Processamento no aparelho", ["A detecção dos pontos anatômicos usa o framework Vision da Apple, e o resumo opcional dos achados usa o modelo do Apple Intelligence no aparelho. Os dois rodam inteiramente no seu aparelho.",
                                   "No Android, a detecção dos pontos, a remoção do fundo e a detecção de rostos usam o Google ML Kit, que também roda inteiramente no seu aparelho; as fotos e os vídeos nunca são enviados."]),
    ("Compartilhamento e exportação", ["Relatórios, imagens e exportações de dados só saem do app quando você mesmo os compartilha, para o destino que escolher. Os rostos são pixelados por padrão nos PDFs e imagens compartilhados, e sempre na imagem de antes e depois feita para o Instagram. As exportações de dados trocam o nome dos clientes por um código de paciente.",
        "No Android, você também pode compartilhar um vídeo de movimento. O app cria uma cópia com os pontos desenhados e sem som, e pixela o rosto do cliente por padrão (você pode mudar isso nos Ajustes). Outras pessoas que aparecem no vídeo não são pixeladas; confira antes de compartilhar."]),
    ("Compras", ["As assinaturas são processadas pela Apple, na App Store. Não recebemos dados de pagamento. Veja a <a {APRIV}>Política de Privacidade da Apple</a>.",
                 "No Android, as assinaturas são processadas pelo Google, no Google Play, e não recebemos dados de pagamento. Veja a <a {GPRIV}>Política de Privacidade do Google</a>."]),
    ("Crianças", ["O app é destinado a profissionais de saúde e atividade física e não é direcionado a crianças."]),
    ("Alterações", ["Se esta política mudar, a nova versão será publicada nesta página com uma nova data."]),
    ("Contato", [f"Dúvidas? Escreva para <a {{MAIL}}>{MAIL}</a> ou <a {{ISSUES}}>abra um chamado</a>."]),
  ],
  s_title="Suporte", s_lead="Dúvidas, problemas ou ideias? Estamos aqui para ajudar.",
  support=[
    ("Contato", [f"<a {{ISSUES}}>Abra um chamado</a> no GitHub ou escreva para <a {{MAIL}}>{MAIL}</a>. Conte qual é o seu aparelho, a versão do Android ou do iOS e o que aconteceu. Não inclua nomes de clientes, fotos ou outros dados pessoais."]),
    ("Recuperar o Pro", ["No Android, o Pro volta sozinho: abra o app num celular conectado ao Google Play com a mesma conta Google que você usou para assinar.",
                         "No iPhone e no iPad, abra a tela do Pro e toque em <strong>Restaurar compras</strong>, com a mesma Conta Apple que você usou para assinar."]),
    ("Gerenciar ou cancelar a assinatura", ["No Android, abra <strong>Ajustes › Gerenciar assinatura</strong> no app, ou o app Google Play › seu perfil › <strong>Pagamentos e assinaturas › Assinaturas</strong>. Para reembolsos, veja a <a {GREFUND}>página de reembolso do Google Play</a>.",
                                            "No iPhone e no iPad, vá em <strong>Ajustes › seu nome › Assinaturas</strong>, ou veja o <a {AGUIDE}>guia da Apple</a>. Para reembolsos, use <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Código universitário e mês grátis", ["Alunos e professores de fisioterapia podem pedir um código pessoal para um ano de Pro: veja o <a {UNI}>programa universitário</a>. No Android, digite o código em <strong>Ajustes › Assinar o Pro › Tenho um código universitário</strong>.",
                                           "Responder \"O que falta no app?\" nos Ajustes ativa o Pro por um mês, uma única vez."]),
    ("Trocar de celular", ["No Android, ligue o backup nos Ajustes do app antes de trocar: os cadastros, os exames e as medidas voltam quando você instala o app no celular novo com a mesma conta do Google. Ele exige bloqueio de tela e o backup do Google ligado nos ajustes do Android. Fotos e vídeos não entram nesse backup, então compartilhe também em PDF os relatórios de que precisar.",
                           "No iPhone e no iPad, os dados vão junto com o backup do iCloud ou do computador quando você o restaura num aparelho novo. Apagar o app apaga os dados."]),
    ("Os pontos parecem errados", ["Os pontos automáticos são um ponto de partida. Use boa luz, um fundo liso e uma foto do corpo inteiro com a câmera nivelada, e arraste qualquer ponto para o lugar certo antes de ler as medidas."]),
    ("Privacidade", ["Os dados dos seus clientes nunca saem do seu aparelho, a não ser que você os compartilhe ou ative o backup. Veja a <a {PRIV}>política de privacidade</a>."]),
  ],
),
"es": dict(
  nav=("Funciones", "Precios", "Privacidad"), home="Inicio", terms="Términos de uso", support_l="Soporte", privacy_l="Privacidad",
  p_title="Política de privacidad", p_h1="Política de <em>privacidad</em>", p_lead="Los datos de tus pacientes se quedan en tu dispositivo, salvo que hagas una copia de seguridad. Nosotros nunca los vemos.",
  updated="<strong>Última actualización:</strong> 24 de diciembre de 2026",
  note="Esta es una traducción. Si hay alguna diferencia, prevalece la <a {EN}>versión en inglés</a>.",
  privacy=[
    ("Datos que recopilamos", ["Solo lo que decidas enviar: una respuesta en el formulario opcional de opinión o un código universitario que escribas en Android (ver ambos abajo). postural.fit no tiene cuenta, inicio de sesión, analíticas, publicidad ni rastreo. La app nunca nos envía los datos de tus pacientes, fotos, vídeos o resultados de evaluaciones, ni los envía a terceros, salvo que actives la copia de seguridad opcional de Google en Android (ver abajo).",
                               "En Android, las bibliotecas Google ML Kit que la app usa en el dispositivo pueden enviar a Google información de diagnóstico limitada (como el modelo del dispositivo, las versiones de la app y de las bibliotecas, el rendimiento y los errores) para seguir funcionando. Nunca incluye fotos, vídeos, datos de pacientes ni resultados de evaluaciones. Consulta los <a {ML}>términos de ML Kit</a>."]),
    ("Formulario de opinión", ["En Ajustes, \"¿Qué le falta a la app?\" te permite enviarnos una respuesta escrita. Solo si tocas Enviar, la app envía tu respuesta junto con la plataforma (iOS o Android), la versión de la app y su idioma a un Formulario de Google nuestro. No se envía nada más: ni datos de pacientes, fotos, vídeos, resultados de evaluaciones, identificadores del dispositivo o datos de contacto, y la respuesta no queda vinculada a ti ni a tu dispositivo. No escribas en ella información personal ni de pacientes.",
                               "Google Forms guarda las respuestas por nosotros, bajo la <a {GPRIV}>Política de privacidad de Google</a>. Solo las leemos para mejorar la app y no las compartimos. Para borrar una respuesta, escríbenos por correo con su texto.",
                               "Enviar una respuesta activa Pro gratis durante 30 días, una sola vez; la fecha de fin se guarda solo en tu dispositivo."]),
    ("Programa universitario", ["Cuando escribes un código universitario en Android, la app nos envía el código y un identificador aleatorio creado solo para esto, para comprobar que el código es válido y que nadie más lo ha usado. No se envían con ellos datos de pacientes, fotos, vídeos ni resultados de evaluaciones. El código es personal, así que podemos saber que el tuyo se ha usado.",
        "Google Firestore guarda para nosotros el código, el identificador y la fecha de uso, en servidores en Brasil, según la <a {GPRIV}>Política de Privacidad de Google</a>. Los usamos solo para gestionar el programa y los borramos si lo pides. La fecha de fin del año gratis se guarda solo en tu dispositivo. En iPhone y iPad, los códigos los emite y verifica Apple.",
        "Si pides un código con nuestro formulario de solicitud (Google Forms), usamos el nombre, el correo, la institución y la carrera que indiques solo para enviarte el código y gestionar el programa, y los borramos si lo pides."]),
    ("Datos guardados en tu dispositivo", ["Los registros de pacientes (nombre, sexo y, de forma opcional, altura, peso y fecha de nacimiento), las fotos y los vídeos de las evaluaciones, los puntos anatómicos, los diagramas de dolor, el consentimiento de imagen firmado, los ajustes y los informes generados se guardan en tu dispositivo, dentro de la app. En iPhone y iPad, el número de pacientes creados en el plan gratuito se guarda en el Llavero del dispositivo; en Android, en el almacenamiento privado de la app.",
                                           "En iPhone y iPad, las copias de seguridad del propio dispositivo (iCloud o computadora) pueden incluir estos datos, bajo los términos de Apple. En Android, la app tiene una copia de seguridad opcional, desactivada de forma predeterminada. Si la activas en Ajustes, los registros de pacientes, las evaluaciones, las medidas, el consentimiento firmado y los ajustes van a la copia de seguridad de Google de tu propia cuenta, cifrados de extremo a extremo, bajo la <a {GPRIV}>Política de privacidad de Google</a>. Las fotos y los vídeos no se incluyen, y nosotros no tenemos acceso a la copia. Los registros que borres en la app salen de ella con la siguiente copia, y al desactivarla la próxima copia reemplaza la guardada por una vacía.",
"Al configurar un teléfono Android nuevo copiando directamente desde el anterior, Android puede copiar todos los datos de la app, fotos y vídeos incluidos, de un teléfono a otro, aunque la copia esté desactivada.",
"Borrar un paciente, una evaluación o la app elimina esos datos del dispositivo.",
                                           "Eres responsable de los datos de pacientes que ingreses y de obtener el consentimiento de tus pacientes."]),
    ("Cámara, fotos y vídeos", ["La cámara se usa solo para fotografiar la postura de un paciente y, en Android, para grabar su movimiento. Las fotos y los vídeos que importas (con el selector de fotos del sistema, en Android) se copian en la app; la app no ve el resto de tu galería.",
                                "En Android, los vídeos de movimiento se graban con la app de cámara del teléfono y se guardan dentro de postural.fit con el sonido que tengan. La app no usa el sonido."]),
    ("Procesamiento en el dispositivo", ["La detección de puntos anatómicos usa el framework Vision de Apple, y el resumen opcional de hallazgos usa el modelo de Apple Intelligence en el dispositivo. Ambos se ejecutan por completo en tu dispositivo.",
                                         "En Android, la detección de puntos, la eliminación del fondo y la detección de rostros usan Google ML Kit, que también se ejecuta por completo en tu dispositivo; las fotos y los vídeos nunca se suben."]),
    ("Compartir y exportar", ["Los informes, las imágenes y las exportaciones de datos solo salen de la app cuando tú los compartes, al destino que elijas. Los rostros se pixelan de forma predeterminada en los PDF e imágenes compartidos, y siempre en la imagen de antes y después hecha para Instagram. Las exportaciones de datos sustituyen el nombre de los pacientes por un código de paciente.",
        "En Android, también puedes compartir un vídeo de movimiento. La app crea una copia con los puntos dibujados y sin sonido, y pixela el rostro del paciente de forma predeterminada (puedes cambiarlo en Ajustes). Las demás personas que aparecen en el vídeo no se pixelan; revísalo antes de compartirlo."]),
    ("Compras", ["Apple procesa las suscripciones a través de la App Store. No recibimos datos de pago. Consulta la <a {APRIV}>Política de privacidad de Apple</a>.",
                 "En Android, Google procesa las suscripciones a través de Google Play, y no recibimos datos de pago. Consulta la <a {GPRIV}>Política de privacidad de Google</a>."]),
    ("Menores", ["La app está pensada para profesionales de la salud y del ejercicio y no está dirigida a menores."]),
    ("Cambios", ["Si esta política cambia, la nueva versión se publicará en esta página con una fecha nueva."]),
    ("Contacto", [f"¿Dudas? Escribe a <a {{MAIL}}>{MAIL}</a> o <a {{ISSUES}}>abre una incidencia</a>."]),
  ],
  s_title="Soporte", s_lead="¿Dudas, errores o ideas? Estamos para ayudarte.",
  support=[
    ("Contacto", [f"<a {{ISSUES}}>Abre una incidencia</a> en GitHub o escribe a <a {{MAIL}}>{MAIL}</a>. Cuéntanos tu dispositivo, la versión de Android o iOS y qué pasó. No incluyas nombres de pacientes, fotos ni otros datos personales."]),
    ("Recuperar Pro", ["En Android, Pro vuelve solo: abre la app en un teléfono con Google Play conectado a la misma cuenta de Google con la que te suscribiste.",
                       "En iPhone y iPad, abre la pantalla de Pro y toca <strong>Restaurar compras</strong>, con la misma Cuenta de Apple con la que te suscribiste."]),
    ("Gestionar o cancelar la suscripción", ["En Android, abre <strong>Ajustes › Gestionar suscripción</strong> en la app, o la app Google Play › tu perfil › <strong>Pagos y suscripciones › Suscripciones</strong>. Para reembolsos, consulta la <a {GREFUND}>página de reembolsos de Google Play</a>.",
                                             "En iPhone y iPad, ve a <strong>Ajustes › tu nombre › Suscripciones</strong>, o consulta la <a {AGUIDE}>guía de Apple</a>. Para reembolsos, usa <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Código universitario y mes gratis", ["Estudiantes y profesores de fisioterapia pueden pedir un código personal para un año de Pro: consulta el <a {UNI}>programa universitario</a>. En Android, escríbelo en <strong>Ajustes › Suscribirse a Pro › Tengo un código universitario</strong>.",
                                           "Responder \"¿Qué le falta a la app?\" en Ajustes activa Pro durante un mes, una sola vez."]),
    ("Cambiar de teléfono", ["En Android, activa la copia de seguridad en los Ajustes de la app antes de cambiar: los registros, las evaluaciones y las medidas vuelven cuando instalas la app en el teléfono nuevo con la misma cuenta de Google. Necesita un bloqueo de pantalla y la copia de Google activada en los ajustes de Android. Las fotos y los vídeos no se incluyen, así que comparte también en PDF los informes que necesites.",
                             "En iPhone y iPad, los datos pasan con la copia de seguridad de iCloud o de la computadora cuando la restauras en un dispositivo nuevo. Borrar la app borra los datos."]),
    ("Los puntos se ven mal", ["Los puntos automáticos son un punto de partida. Usa buena luz, un fondo liso y una foto de cuerpo entero con la cámara nivelada, y arrastra cualquier punto a su lugar antes de leer las medidas."]),
    ("Privacidad", ["Los datos de tus pacientes nunca salen de tu dispositivo a menos que los compartas o actives la copia de seguridad. Consulta la <a {PRIV}>política de privacidad</a>."]),
  ],
),
"fr": dict(
  nav=("Fonctions", "Tarifs", "Confidentialité"), home="Accueil", terms="Conditions d'utilisation", support_l="Assistance", privacy_l="Confidentialité",
  p_title="Politique de confidentialité", p_h1="Politique de <em>confidentialité</em>", p_lead="Les données de vos patients restent sur votre appareil, sauf si vous les sauvegardez. Nous ne les voyons jamais.",
  updated="<strong>Dernière mise à jour :</strong> 24 décembre 2026",
  note="Ceci est une traduction. En cas de différence, la <a {EN}>version anglaise</a> prévaut.",
  privacy=[
    ("Données collectées", ["Uniquement ce que vous choisissez d'envoyer : une réponse au formulaire d'avis facultatif ou un code universitaire saisi sur Android (voir ci-dessous pour les deux). postural.fit n'a ni compte, ni connexion, ni mesure d'audience, ni publicité, ni suivi. L'appli n'envoie jamais les données de vos patients, leurs photos, leurs vidéos ou les résultats des examens, ni à nous ni à des tiers, sauf si vous activez la sauvegarde Google facultative sur Android (voir ci-dessous).",
                            "Sur Android, les bibliothèques Google ML Kit que l'appli utilise sur l'appareil peuvent envoyer à Google des informations de diagnostic limitées (comme le modèle de l'appareil, les versions de l'appli et des bibliothèques, les performances et les erreurs) pour continuer à fonctionner. Cela n'inclut jamais de photos, de vidéos, de données de patients ni de résultats d'examens. Voir les <a {ML}>conditions de ML Kit</a>."]),
    ("Formulaire d'avis", ["Dans Réglages, « Que manque-t-il à l'appli ? » vous permet de nous envoyer une réponse écrite. Seulement si vous touchez Envoyer, l'appli transmet votre réponse avec la plateforme (iOS ou Android), la version de l'appli et sa langue à un formulaire Google qui nous appartient. Rien d'autre n'est envoyé : aucune donnée de patient, photo, vidéo, résultat d'examen, identifiant d'appareil ni coordonnée, et la réponse n'est liée ni à vous ni à votre appareil. N'y écrivez pas d'informations personnelles ou concernant vos patients.",
                           "Google Forms conserve les réponses pour nous, selon les <a {GPRIV}>Règles de confidentialité de Google</a>. Nous les lisons uniquement pour améliorer l'appli et ne les partageons pas. Pour faire supprimer une réponse, envoyez-nous un e-mail avec son texte.",
                           "L'envoi d'une réponse active Pro gratuitement pendant 30 jours, une seule fois ; la date de fin est conservée uniquement sur votre appareil."]),
    ("Programme universitaire", ["Lorsque vous saisissez un code universitaire sur Android, l'appli nous envoie le code et un identifiant aléatoire créé uniquement pour cela, afin de vérifier que le code est valide et que personne d'autre ne l'a utilisé. Aucune donnée de patient, photo, vidéo ni résultat d'examen n'est envoyé avec eux. Le code est personnel : nous pouvons donc savoir que le vôtre a été utilisé.",
        "Google Firestore conserve pour nous le code, l'identifiant et la date d'utilisation, sur des serveurs au Brésil, selon les <a {GPRIV}>Règles de confidentialité de Google</a>. Nous les utilisons uniquement pour gérer le programme et les supprimons sur demande. La date de fin de l'année gratuite est conservée uniquement sur votre appareil. Sur iPhone et iPad, les codes sont émis et vérifiés par Apple.",
        "Si vous demandez un code via notre formulaire de demande (Google Forms), nous utilisons le nom, l'e-mail, l'établissement et la formation indiqués uniquement pour vous envoyer le code et gérer le programme, et nous les supprimons sur demande."]),
    ("Données conservées sur votre appareil", ["Les fiches patients (nom, sexe et, en option, taille, poids et date de naissance), les photos et vidéos d'examen, les repères, les schémas de douleur, le consentement signé, les réglages et les rapports générés sont conservés sur votre appareil, dans l'appli. Sur iPhone et iPad, le nombre de patients créés avec la version gratuite est conservé dans le trousseau de l'appareil ; sur Android, dans le stockage privé de l'appli.",
                                               "Sur iPhone et iPad, les sauvegardes de l'appareil (iCloud ou ordinateur) peuvent inclure ces données, selon les conditions d'Apple. Sur Android, l'appli propose une sauvegarde facultative, désactivée par défaut. Si vous l'activez dans les Réglages, les fiches patients, les examens, les mesures, le consentement signé et les réglages sont envoyés dans la sauvegarde Google de votre propre compte, chiffrés de bout en bout, selon les <a {GPRIV}>Règles de confidentialité de Google</a>. Les photos et les vidéos ne sont pas incluses, et nous n'avons pas accès à cette sauvegarde. Les données que vous supprimez dans l'appli en disparaissent à la sauvegarde suivante, et si vous la désactivez, la prochaine sauvegarde remplace la copie enregistrée par une copie vide.",
"Lorsque vous configurez un nouveau téléphone Android en copiant directement l'ancien, Android peut copier toutes les données de l'appli, photos et vidéos comprises, d'un téléphone à l'autre, même si la sauvegarde est désactivée.",
"Supprimer un patient, un examen ou l'appli efface ces données de l'appareil.",
                                               "Vous êtes responsable des données de patients que vous saisissez et de l'obtention du consentement de vos patients."]),
    ("Appareil photo, photos et vidéos", ["L'appareil photo sert uniquement à photographier la posture d'un patient et, sur Android, à filmer ses mouvements. Les photos et les vidéos que vous importez (via le sélecteur de photos du système sur Android) sont copiées dans l'appli ; l'appli ne voit pas le reste de votre photothèque.",
                                          "Sur Android, les vidéos de mouvement sont enregistrées avec l'application appareil photo du téléphone et conservées dans postural.fit avec le son qu'elles contiennent. L'appli n'utilise pas le son."]),
    ("Traitement sur l'appareil", ["La détection des repères utilise le framework Vision d'Apple, et le résumé facultatif des observations utilise le modèle sur l'appareil d'Apple Intelligence. Les deux fonctionnent entièrement sur votre appareil.",
                                   "Sur Android, la détection des repères, la suppression de l'arrière-plan et la détection des visages utilisent Google ML Kit, qui fonctionne lui aussi entièrement sur votre appareil ; les photos et les vidéos ne sont jamais envoyées."]),
    ("Partage et export", ["Les rapports, images et exports de données ne quittent l'appli que lorsque vous les partagez vous-même, vers la destination de votre choix. Les visages sont pixelisés par défaut sur les PDF et images partagés, et toujours sur l'image avant/après créée pour Instagram. Les exports de données remplacent le nom des patients par un code patient.",
        "Sur Android, vous pouvez aussi partager une vidéo de mouvement. L'appli crée une copie avec les repères dessinés et sans le son, et pixelise par défaut le visage du patient (modifiable dans Réglages). Les autres personnes visibles dans la vidéo ne sont pas pixelisées ; vérifiez-la avant de la partager."]),
    ("Achats", ["Les abonnements sont traités par Apple via l'App Store. Nous ne recevons aucune donnée de paiement. Voir les <a {APRIV}>Engagements de confidentialité d'Apple</a>.",
                "Sur Android, les abonnements sont traités par Google via Google Play, et nous ne recevons aucune donnée de paiement. Voir les <a {GPRIV}>Règles de confidentialité de Google</a>."]),
    ("Enfants", ["L'appli est destinée aux professionnels de la santé et du sport et ne s'adresse pas aux enfants."]),
    ("Modifications", ["Si cette politique change, la nouvelle version sera publiée sur cette page avec une nouvelle date."]),
    ("Contact", [f"Des questions ? Écrivez à <a {{MAIL}}>{MAIL}</a> ou <a {{ISSUES}}>ouvrez un ticket</a>."]),
  ],
  s_title="Assistance", s_lead="Questions, bugs ou idées ? Nous sommes là pour vous aider.",
  support=[
    ("Contact", [f"<a {{ISSUES}}>Ouvrez un ticket</a> sur GitHub ou écrivez à <a {{MAIL}}>{MAIL}</a>. Indiquez votre appareil, la version d'Android ou d'iOS et ce qui s'est passé. N'incluez pas de noms de patients, de photos ni d'autres données personnelles."]),
    ("Récupérer Pro", ["Sur Android, Pro revient tout seul : ouvrez l'appli sur un téléphone connecté à Google Play avec le compte Google utilisé pour l'abonnement.",
                       "Sur iPhone et iPad, ouvrez l'écran Pro et touchez <strong>Restaurer les achats</strong>, connecté avec le compte Apple utilisé pour l'abonnement."]),
    ("Gérer ou résilier l'abonnement", ["Sur Android, ouvrez <strong>Réglages › Gérer l'abonnement</strong> dans l'appli, ou l'appli Google Play › votre profil › <strong>Paiements et abonnements › Abonnements</strong>. Pour un remboursement, voir la <a {GREFUND}>page de remboursement de Google Play</a>.",
                                        "Sur iPhone et iPad, allez dans <strong>Réglages › votre nom › Abonnements</strong>, ou voir le <a {AGUIDE}>guide d'Apple</a>. Pour un remboursement, utilisez <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Code universitaire et mois gratuit", ["Les étudiants et enseignants en kinésithérapie peuvent demander un code personnel pour un an de Pro : voir le <a {UNI}>programme universitaire</a>. Sur Android, saisissez-le dans <strong>Réglages › Passer à Pro › J'ai un code universitaire</strong>.",
                                            "Répondre à « Que manque-t-il à l'appli ? » dans Réglages active Pro pendant un mois, une seule fois."]),
    ("Changer de téléphone", ["Sur Android, activez la sauvegarde dans les Réglages de l'appli avant de changer : les fiches, les examens et les mesures reviennent lorsque vous installez l'appli sur le nouveau téléphone avec le même compte Google. Il faut un verrouillage d'écran et la sauvegarde Google activée dans les réglages d'Android. Les photos et les vidéos n'y figurent pas : partagez aussi en PDF les rapports dont vous avez besoin.",
                              "Sur iPhone et iPad, les données suivent votre sauvegarde iCloud ou ordinateur lorsque vous la restaurez sur un nouvel appareil. Supprimer l'appli efface les données."]),
    ("Les repères semblent faux", ["Les repères automatiques sont un point de départ. Utilisez une bonne lumière, un fond uni et une photo en pied avec l'appareil de niveau, puis faites glisser chaque repère au bon endroit avant de lire les mesures."]),
    ("Confidentialité", ["Les données de vos patients ne quittent jamais votre appareil, sauf si vous les partagez ou activez la sauvegarde. Voir la <a {PRIV}>politique de confidentialité</a>."]),
  ],
),
"de": dict(
  nav=("Funktionen", "Preise", "Datenschutz"), home="Startseite", terms="Nutzungsbedingungen", support_l="Support", privacy_l="Datenschutz",
  p_title="Datenschutzerklärung", p_h1="Daten<em>schutz</em>", p_lead="Die Daten Ihrer Klienten bleiben auf Ihrem Gerät, sofern Sie kein Backup anlegen. Wir sehen sie nie.",
  updated="<strong>Zuletzt aktualisiert:</strong> 24. Dezember 2026",
  note="Dies ist eine Übersetzung. Bei Abweichungen gilt die <a {EN}>englische Fassung</a>.",
  privacy=[
    ("Welche Daten wir erheben", ["Nur das, was Sie selbst senden: eine Antwort im optionalen Feedback-Formular oder einen Hochschulcode, den Sie unter Android eingeben (beides siehe unten). postural.fit hat kein Konto, keine Anmeldung, keine Analyse, keine Werbung und kein Tracking. Die App sendet die Daten Ihrer Klienten, Fotos, Videos oder Untersuchungsergebnisse nie an uns und auch nicht an Dritte, es sei denn, Sie schalten unter Android das optionale Google-Backup ein (siehe unten).",
                                  "Unter Android können die Google-ML-Kit-Bibliotheken, die die App auf dem Gerät nutzt, begrenzte Diagnosedaten an Google senden (etwa Gerätemodell, App- und Bibliotheksversionen, Leistung und Fehler), damit sie weiter funktionieren. Fotos, Videos, Klientendaten oder Untersuchungsergebnisse sind nie enthalten. Siehe die <a {ML}>Bedingungen von ML Kit</a>."]),
    ("Feedback-Formular", ["In den Einstellungen können Sie uns unter „Was fehlt in der App?“ eine schriftliche Antwort senden. Nur wenn Sie auf Senden tippen, übermittelt die App Ihre Antwort zusammen mit der Plattform (iOS oder Android), der App-Version und der App-Sprache an ein Google-Formular, das uns gehört. Sonst wird nichts gesendet: keine Klientendaten, Fotos, Videos, Untersuchungsergebnisse, Gerätekennungen oder Kontaktdaten, und die Antwort ist weder mit Ihnen noch mit Ihrem Gerät verknüpft. Bitte schreiben Sie keine persönlichen Daten oder Klientendaten hinein.",
                           "Google Forms speichert die Antworten für uns, gemäß der <a {GPRIV}>Datenschutzerklärung von Google</a>. Wir lesen sie nur, um die App zu verbessern, und geben sie nicht weiter. Um eine Antwort löschen zu lassen, schicken Sie uns eine E-Mail mit ihrem Text.",
                           "Das Senden einer Antwort schaltet Pro einmalig für 30 Tage kostenlos frei; das Enddatum wird nur auf Ihrem Gerät gespeichert."]),
    ("Hochschulprogramm", ["Wenn Sie unter Android einen Hochschulcode eingeben, sendet uns die App den Code und eine nur dafür erstellte zufällige Kennung, damit wir prüfen können, ob der Code gültig ist und noch von niemand anderem verwendet wurde. Klientendaten, Fotos, Videos oder Untersuchungsergebnisse werden dabei nicht gesendet. Der Code ist persönlich, daher können wir erkennen, dass Ihrer verwendet wurde.",
        "Google Firestore speichert für uns den Code, die Kennung und das Datum der Verwendung auf Servern in Brasilien, gemäß der <a {GPRIV}>Datenschutzerklärung von Google</a>. Wir verwenden diese Daten nur für das Programm und löschen sie auf Anfrage. Das Enddatum des kostenlosen Jahres wird nur auf Ihrem Gerät gespeichert. Auf iPhone und iPad werden Codes von Apple ausgegeben und geprüft.",
        "Wenn Sie einen Code über unser Anfrageformular (Google Forms) anfordern, verwenden wir Name, E-Mail, Hochschule und Studiengang nur, um Ihnen den Code zu senden und das Programm durchzuführen, und löschen sie auf Anfrage."]),
    ("Auf Ihrem Gerät gespeicherte Daten", ["Klientendaten (Name, Geschlecht und optional Größe, Gewicht und Geburtsdatum), Untersuchungsfotos und -videos, Körperpunkte, Schmerzdiagramme, unterschriebene Einwilligungen, Einstellungen und erstellte Berichte werden auf Ihrem Gerät in der App gespeichert. Auf iPhone und iPad wird die Zahl der in der kostenlosen Version angelegten Klienten im Schlüsselbund des Geräts gespeichert, unter Android im privaten Speicher der App.",
                                            "Auf iPhone und iPad können die Backups Ihres Geräts (iCloud oder Computer) diese Daten enthalten, gemäß den Bedingungen von Apple. Unter Android bietet die App ein optionales Backup, das standardmäßig ausgeschaltet ist. Wenn Sie es in den Einstellungen einschalten, werden Klientendaten, Untersuchungen, Messwerte, unterschriebene Einwilligungen und Einstellungen Ende-zu-Ende-verschlüsselt im Google-Backup Ihres eigenen Google-Kontos gespeichert, gemäß der <a {GPRIV}>Datenschutzerklärung von Google</a>. Fotos und Videos sind nicht enthalten, und wir haben keinen Zugriff auf das Backup. Daten, die Sie in der App löschen, verschwinden mit dem nächsten Backup daraus; wenn Sie es ausschalten, ersetzt das nächste Backup die gespeicherte Kopie durch eine leere.",
"Wenn Sie ein neues Android-Telefon direkt vom alten kopieren, kann Android alle Daten der App, einschließlich Fotos und Videos, von Telefon zu Telefon übertragen, auch bei ausgeschaltetem Backup.",
"Das Löschen eines Klienten, einer Untersuchung oder der App entfernt diese Daten vom Gerät.",
                                            "Sie sind für die eingegebenen Klientendaten und für die Einholung der Einwilligung Ihrer Klienten verantwortlich."]),
    ("Kamera, Fotos und Videos", ["Die Kamera wird nur verwendet, um die Haltung eines Klienten zu fotografieren und unter Android seine Bewegung zu filmen. Importierte Fotos und Videos (unter Android über die Fotoauswahl des Systems) werden in die App kopiert; die App sieht den Rest Ihrer Mediathek nicht.",
                                  "Unter Android werden Bewegungsvideos mit der Kamera-App Ihres Telefons aufgenommen und mit dem enthaltenen Ton in postural.fit gespeichert. Die App verwendet den Ton nicht."]),
    ("Verarbeitung auf dem Gerät", ["Die Erkennung der Körperpunkte nutzt das Vision-Framework von Apple, und die optionale Zusammenfassung der Befunde nutzt das On-Device-Modell von Apple Intelligence. Beides läuft vollständig auf Ihrem Gerät.",
                                    "Unter Android nutzen Punkterkennung, Hintergrundentfernung und Gesichtserkennung Google ML Kit, das ebenfalls vollständig auf Ihrem Gerät läuft; Fotos und Videos werden nie hochgeladen."]),
    ("Teilen und Export", ["Berichte, Bilder und Datenexporte verlassen die App nur, wenn Sie sie selbst teilen, an das Ziel Ihrer Wahl. Gesichter werden in geteilten PDFs und Bildern standardmäßig verpixelt und im Vorher-Nachher-Bild für Instagram immer. Datenexporte ersetzen die Namen der Klienten durch einen Patientencode.",
        "Unter Android können Sie auch ein Bewegungsvideo teilen. Die App erstellt eine Kopie mit eingezeichneten Punkten und ohne Ton und verpixelt standardmäßig das Gesicht des Klienten (in den Einstellungen änderbar). Andere Personen im Video werden nicht verpixelt; prüfen Sie es vor dem Teilen."]),
    ("Käufe", ["Abos werden von Apple über den App Store abgewickelt. Wir erhalten keine Zahlungsdaten. Siehe die <a {APRIV}>Datenschutzrichtlinie von Apple</a>.",
               "Unter Android werden Abos von Google über Google Play abgewickelt, und wir erhalten keine Zahlungsdaten. Siehe die <a {GPRIV}>Datenschutzerklärung von Google</a>."]),
    ("Kinder", ["Die App richtet sich an Fachleute aus Gesundheit und Fitness und nicht an Kinder."]),
    ("Änderungen", ["Ändert sich diese Erklärung, wird die neue Fassung mit neuem Datum auf dieser Seite veröffentlicht."]),
    ("Kontakt", [f"Fragen? Schreiben Sie an <a {{MAIL}}>{MAIL}</a> oder <a {{ISSUES}}>eröffnen Sie ein Issue</a>."]),
  ],
  s_title="Support", s_lead="Fragen, Fehler oder Ideen? Wir helfen gern.",
  support=[
    ("Kontakt", [f"<a {{ISSUES}}>Eröffnen Sie ein Issue</a> auf GitHub oder schreiben Sie an <a {{MAIL}}>{MAIL}</a>. Nennen Sie Ihr Gerät, die Android- oder iOS-Version und was passiert ist. Bitte keine Klientennamen, Fotos oder anderen personenbezogenen Daten mitschicken."]),
    ("Pro wiederherstellen", ["Unter Android kommt Pro von selbst zurück: Öffnen Sie die App auf einem Smartphone, das bei Google Play mit dem Google-Konto angemeldet ist, mit dem Sie das Abo abgeschlossen haben.",
                              "Auf iPhone und iPad öffnen Sie den Pro-Bildschirm und tippen auf <strong>Käufe wiederherstellen</strong>, angemeldet mit dem Apple Account, mit dem Sie das Abo abgeschlossen haben."]),
    ("Abo verwalten oder kündigen", ["Unter Android öffnen Sie in der App <strong>Einstellungen › Abo verwalten</strong> oder die Google-Play-App › Ihr Profil › <strong>Zahlungen und Abos › Abos</strong>. Zu Erstattungen siehe die <a {GREFUND}>Erstattungsseite von Google Play</a>.",
                                     "Auf iPhone und iPad gehen Sie zu <strong>Einstellungen › Ihr Name › Abonnements</strong> oder lesen Sie die <a {AGUIDE}>Anleitung von Apple</a>. Erstattungen beantragen Sie über <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Hochschulcode und Gratismonat", ["Studierende und Lehrende der Physiotherapie können einen persönlichen Code für ein Jahr Pro anfordern: siehe das <a {UNI}>Hochschulprogramm</a>. Unter Android geben Sie ihn unter <strong>Einstellungen › Auf Pro upgraden › Ich habe einen Hochschulcode</strong> ein.",
                                       "Wer in den Einstellungen „Was fehlt in der App?“ beantwortet, erhält einmalig einen Monat Pro."]),
    ("Neues Smartphone", ["Schalten Sie unter Android vor dem Wechsel die Datensicherung in den Einstellungen der App ein: Klientendaten, Untersuchungen und Messwerte kommen zurück, wenn Sie die App mit demselben Google-Konto auf dem neuen Smartphone installieren. Dafür müssen eine Displaysperre eingerichtet und die Google-Sicherung in den Android-Einstellungen aktiviert sein. Fotos und Videos sind nicht enthalten; teilen Sie die benötigten Berichte daher auch als PDF.",
                          "Auf iPhone und iPad wandern die Daten mit dem iCloud- oder Computer-Backup mit, wenn Sie es auf einem neuen Gerät wiederherstellen. Das Löschen der App löscht die Daten."]),
    ("Die Punkte sitzen falsch", ["Die automatischen Punkte sind ein Ausgangspunkt. Sorgen Sie für gutes Licht, einen ruhigen Hintergrund und ein Ganzkörperfoto mit geradem Gerät, und ziehen Sie jeden Punkt an die richtige Stelle, bevor Sie die Messwerte ablesen."]),
    ("Datenschutz", ["Die Daten Ihrer Klienten verlassen Ihr Gerät nie, es sei denn, Sie teilen sie oder aktivieren das Backup. Siehe die <a {PRIV}>Datenschutzerklärung</a>."]),
  ],
),
"it": dict(
  nav=("Funzioni", "Prezzi", "Privacy"), home="Home", terms="Termini d'uso", support_l="Assistenza", privacy_l="Privacy",
  p_title="Informativa sulla privacy", p_h1="Informativa sulla <em>privacy</em>", p_lead="I dati dei tuoi clienti restano sul tuo dispositivo, a meno che tu non faccia un backup. Noi non li vediamo mai.",
  updated="<strong>Ultimo aggiornamento:</strong> 24 dicembre 2026",
  note="Questa è una traduzione. In caso di differenze, prevale la <a {EN}>versione inglese</a>.",
  privacy=[
    ("Dati che raccogliamo", ["Solo ciò che scegli di inviare: una risposta nel modulo facoltativo di feedback o un codice universitario inserito su Android (vedi sotto per entrambi). postural.fit non ha account, accesso, analisi, pubblicità né tracciamento. L'app non invia mai i dati dei tuoi clienti, le foto, i video o i risultati delle valutazioni a noi, né a terzi, a meno che tu non attivi il backup Google facoltativo su Android (vedi sotto).",
                              "Su Android, le librerie Google ML Kit che l'app usa sul dispositivo possono inviare a Google informazioni diagnostiche limitate (come il modello del dispositivo, le versioni dell'app e delle librerie, prestazioni ed errori) per continuare a funzionare. Non includono mai foto, video, dati dei clienti o risultati delle valutazioni. Vedi i <a {ML}>termini di ML Kit</a>."]),
    ("Modulo di feedback", ["In Impostazioni, \"Cosa manca nell'app?\" ti permette di inviarci una risposta scritta. Solo se tocchi Invia, l'app invia la tua risposta insieme alla piattaforma (iOS o Android), alla versione dell'app e alla lingua dell'app a un Modulo Google di nostra proprietà. Non viene inviato nient'altro: nessun dato dei clienti, foto, video, risultato delle valutazioni, identificativo del dispositivo o dato di contatto, e la risposta non è collegata a te né al tuo dispositivo. Non scrivere informazioni personali o dei clienti.",
                            "Google Moduli conserva le risposte per noi, secondo le <a {GPRIV}>Norme sulla privacy di Google</a>. Le leggiamo solo per migliorare l'app e non le condividiamo. Per far cancellare una risposta, scrivici un'e-mail con il suo testo.",
                            "L'invio di una risposta attiva Pro gratis per 30 giorni, una sola volta; la data di fine è conservata solo sul tuo dispositivo."]),
    ("Programma universitario", ["Quando inserisci un codice universitario su Android, l'app ci invia il codice e un identificatore casuale creato solo per questo, per verificare che il codice sia valido e che nessun altro lo abbia usato. Non vengono inviati dati dei clienti, foto, video o risultati delle valutazioni. Il codice è personale, quindi possiamo sapere che il tuo è stato usato.",
        "Google Firestore conserva per noi il codice, l'identificatore e la data di utilizzo, su server in Brasile, secondo le <a {GPRIV}>Norme sulla privacy di Google</a>. Li usiamo solo per gestire il programma e li cancelliamo su richiesta. La data di fine dell'anno gratuito è conservata solo sul tuo dispositivo. Su iPhone e iPad, i codici sono emessi e verificati da Apple.",
        "Se richiedi un codice con il nostro modulo di richiesta (Google Moduli), usiamo nome, e-mail, ateneo e corso indicati solo per inviarti il codice e gestire il programma, e li cancelliamo su richiesta."]),
    ("Dati conservati sul tuo dispositivo", ["Le schede dei clienti (nome, sesso e, facoltativamente, altezza, peso e data di nascita), le foto e i video delle valutazioni, i punti anatomici, i diagrammi del dolore, il consenso firmato, le impostazioni e i referti creati sono conservati sul tuo dispositivo, all'interno dell'app. Su iPhone e iPad, il numero di clienti creati con il piano gratuito è conservato nel portachiavi del dispositivo; su Android, nella memoria privata dell'app.",
                                             "Su iPhone e iPad, i backup del dispositivo (iCloud o computer) possono includere questi dati, secondo i termini di Apple. Su Android, l'app offre un backup facoltativo, disattivato per impostazione predefinita. Se lo attivi nelle Impostazioni, le schede dei clienti, le valutazioni, le misure, il consenso firmato e le impostazioni vanno nel backup Google del tuo account, con crittografia end-to-end, secondo le <a {GPRIV}>Norme sulla privacy di Google</a>. Foto e video non sono inclusi e noi non abbiamo accesso al backup. I dati che elimini nell'app ne escono con il backup successivo; se lo disattivi, il backup successivo sostituisce la copia salvata con una vuota.",
"Quando configuri un nuovo telefono Android copiando direttamente da quello vecchio, Android può copiare tutti i dati dell'app, foto e video inclusi, da un telefono all'altro, anche con il backup disattivato.",
"Eliminare un cliente, una valutazione o l'app rimuove quei dati dal dispositivo.",
                                             "Sei responsabile dei dati dei clienti che inserisci e dell'ottenimento del loro consenso."]),
    ("Fotocamera, foto e video", ["La fotocamera viene usata solo per fotografare la postura di un cliente e, su Android, per filmarne il movimento. Le foto e i video che importi (con il selettore di foto di sistema su Android) vengono copiati nell'app; l'app non vede il resto della tua galleria.",
                                  "Su Android, i video di movimento vengono registrati con l'app fotocamera del telefono e salvati in postural.fit con l'eventuale audio. L'app non usa l'audio."]),
    ("Elaborazione sul dispositivo", ["Il rilevamento dei punti anatomici usa il framework Vision di Apple, e il riepilogo facoltativo dei rilievi usa il modello sul dispositivo di Apple Intelligence. Entrambi funzionano interamente sul tuo dispositivo.",
                                      "Su Android, il rilevamento dei punti, la rimozione dello sfondo e il rilevamento dei volti usano Google ML Kit, che funziona anch'esso interamente sul tuo dispositivo; le foto e i video non vengono mai caricati."]),
    ("Condivisione ed esportazione", ["Referti, immagini ed esportazioni di dati escono dall'app solo quando li condividi tu, verso la destinazione che scegli. I volti sono pixelati per impostazione predefinita nei PDF e nelle immagini condivise, e sempre nell'immagine prima e dopo creata per Instagram. Le esportazioni di dati sostituiscono il nome dei clienti con un codice paziente.",
        "Su Android puoi condividere anche un video di movimento. L'app crea una copia con i punti disegnati e senza audio, e pixela il volto del cliente per impostazione predefinita (puoi cambiarlo in Impostazioni). Le altre persone presenti nel video non vengono pixelate; controllalo prima di condividerlo."]),
    ("Acquisti", ["Gli abbonamenti sono gestiti da Apple tramite l'App Store. Non riceviamo dati di pagamento. Vedi l'<a {APRIV}>Informativa sulla privacy di Apple</a>.",
                  "Su Android, gli abbonamenti sono gestiti da Google tramite Google Play, e non riceviamo dati di pagamento. Vedi le <a {GPRIV}>Norme sulla privacy di Google</a>."]),
    ("Minori", ["L'app è pensata per professionisti della salute e del fitness e non è rivolta ai minori."]),
    ("Modifiche", ["Se questa informativa cambia, la nuova versione sarà pubblicata su questa pagina con una nuova data."]),
    ("Contatti", [f"Domande? Scrivi a <a {{MAIL}}>{MAIL}</a> o <a {{ISSUES}}>apri una segnalazione</a>."]),
  ],
  s_title="Assistenza", s_lead="Domande, problemi o idee? Siamo qui per aiutarti.",
  support=[
    ("Contatti", [f"<a {{ISSUES}}>Apri una segnalazione</a> su GitHub o scrivi a <a {{MAIL}}>{MAIL}</a>. Indica il dispositivo, la versione di Android o iOS e cosa è successo. Non includere nomi di clienti, foto o altri dati personali."]),
    ("Ripristinare Pro", ["Su Android, Pro torna da solo: apri l'app su un telefono collegato a Google Play con lo stesso account Google usato per l'abbonamento.",
                          "Su iPhone e iPad, apri la schermata Pro e tocca <strong>Ripristina acquisti</strong>, con lo stesso Account Apple usato per l'abbonamento."]),
    ("Gestire o disdire l'abbonamento", ["Su Android, apri <strong>Impostazioni › Gestisci abbonamento</strong> nell'app, oppure l'app Google Play › il tuo profilo › <strong>Pagamenti e abbonamenti › Abbonamenti</strong>. Per i rimborsi, vedi la <a {GREFUND}>pagina dei rimborsi di Google Play</a>.",
                                         "Su iPhone e iPad, vai in <strong>Impostazioni › il tuo nome › Abbonamenti</strong>, oppure vedi la <a {AGUIDE}>guida di Apple</a>. Per i rimborsi, usa <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Codice universitario e mese gratis", ["Studenti e docenti di fisioterapia possono richiedere un codice personale per un anno di Pro: vedi il <a {UNI}>programma universitario</a>. Su Android, inseriscilo in <strong>Impostazioni › Passa a Pro › Ho un codice universitario</strong>.",
                                            "Rispondere a \"Cosa manca nell'app?\" in Impostazioni attiva Pro per un mese, una sola volta."]),
    ("Cambiare telefono", ["Su Android, attiva il backup nelle Impostazioni dell'app prima di cambiare: schede, valutazioni e misure tornano quando installi l'app sul nuovo telefono con lo stesso account Google. Servono un blocco schermo e il backup Google attivo nelle impostazioni di Android. Foto e video non sono inclusi, quindi condividi anche in PDF i referti che ti servono.",
                           "Su iPhone e iPad, i dati seguono il backup iCloud o del computer quando lo ripristini su un nuovo dispositivo. Eliminare l'app elimina i dati."]),
    ("I punti sembrano sbagliati", ["I punti automatici sono un punto di partenza. Usa una buona luce, uno sfondo uniforme e una foto a figura intera con la fotocamera in bolla, poi trascina ogni punto al posto giusto prima di leggere le misure."]),
    ("Privacy", ["I dati dei tuoi clienti non escono mai dal tuo dispositivo, a meno che tu non li condivida o attivi il backup. Vedi l'<a {PRIV}>informativa sulla privacy</a>."]),
  ],
),
"nl": dict(
  nav=("Functies", "Prijzen", "Privacy"), home="Home", terms="Gebruiksvoorwaarden", support_l="Support", privacy_l="Privacy",
  p_title="Privacybeleid", p_h1="Privacy<em>beleid</em>", p_lead="De gegevens van je cliënten blijven op je apparaat, tenzij je er een back-up van maakt. Wij zien ze nooit.",
  updated="<strong>Laatst bijgewerkt:</strong> 24 december 2026",
  note="Dit is een vertaling. Bij verschillen geldt de <a {EN}>Engelse versie</a>.",
  privacy=[
    ("Welke gegevens we verzamelen", ["Alleen wat je zelf verstuurt: een antwoord in het optionele feedbackformulier of een universiteitscode die je op Android invoert (zie hieronder voor beide). postural.fit heeft geen account, geen inlog, geen analytics, geen advertenties en geen tracking. De app stuurt de gegevens van je cliënten, foto's, video's of onderzoeksresultaten nooit naar ons, en ook niet naar derden, tenzij je op Android de optionele Google-back-up aanzet (zie hieronder).",
                                      "Op Android kunnen de Google ML Kit-bibliotheken die de app op het apparaat gebruikt beperkte diagnostische gegevens naar Google sturen (zoals het apparaatmodel, de versies van de app en de bibliotheken, prestaties en fouten) om te blijven werken. Dit bevat nooit foto's, video's, cliëntgegevens of onderzoeksresultaten. Zie de <a {ML}>voorwaarden van ML Kit</a>."]),
    ("Feedbackformulier", ["Bij Instellingen kun je ons via ‘Wat mist er in de app?’ een geschreven antwoord sturen. Alleen als je op Versturen tikt, stuurt de app je antwoord samen met het platform (iOS of Android), de appversie en de taal van de app naar een Google-formulier van ons. Verder wordt niets verstuurd: geen cliëntgegevens, foto's, video's, onderzoeksresultaten, apparaat-ID's of contactgegevens, en het antwoord is niet aan jou of je apparaat gekoppeld. Schrijf er geen persoonlijke of cliëntgegevens in.",
                           "Google Formulieren bewaart de antwoorden voor ons, onder het <a {GPRIV}>privacybeleid van Google</a>. We lezen ze alleen om de app te verbeteren en delen ze niet. Wil je een antwoord laten verwijderen, mail ons dan de tekst ervan.",
                           "Het versturen van een antwoord zet Pro eenmalig 30 dagen gratis aan; de einddatum wordt alleen op je apparaat bewaard."]),
    ("Onderwijsprogramma", ["Als je op Android een universiteitscode invoert, stuurt de app ons de code en een willekeurige identificatie die alleen hiervoor is gemaakt, zodat we kunnen controleren of de code geldig is en niemand anders hem heeft gebruikt. Er gaan geen cliëntgegevens, foto's, video's of onderzoeksresultaten mee. De code is persoonlijk, dus we kunnen zien dat die van jou is gebruikt.",
        "Google Firestore bewaart voor ons de code, de identificatie en de gebruiksdatum, op servers in Brazilië, volgens het <a {GPRIV}>Privacybeleid van Google</a>. We gebruiken ze alleen om het programma uit te voeren en verwijderen ze op verzoek. De einddatum van het gratis jaar wordt alleen op je apparaat bewaard. Op iPhone en iPad worden codes door Apple uitgegeven en gecontroleerd.",
        "Vraag je een code aan via ons aanvraagformulier (Google Formulieren), dan gebruiken we de opgegeven naam, het e-mailadres, de instelling en de opleiding alleen om je de code te sturen en het programma uit te voeren, en verwijderen we ze op verzoek."]),
    ("Gegevens op je apparaat", ["Cliëntgegevens (naam, geslacht en optioneel lengte, gewicht en geboortedatum), onderzoeksfoto's en -video's, punten, pijndiagrammen, getekende toestemming, instellingen en gemaakte rapporten worden op je apparaat bewaard, in de app. Op iPhone en iPad wordt het aantal cliënten dat met de gratis versie is aangemaakt in de sleutelhanger van het apparaat bewaard; op Android in de privéopslag van de app.",
                                 "Op iPhone en iPad kunnen de back-ups van je apparaat (iCloud of computer) deze gegevens bevatten, onder de voorwaarden van Apple. Op Android heeft de app een optionele back-up, die standaard uitstaat. Als je die bij Instellingen aanzet, gaan cliëntgegevens, onderzoeken, metingen, getekende toestemming en instellingen naar de Google-back-up van je eigen Google-account, end-to-end versleuteld, onder het <a {GPRIV}>privacybeleid van Google</a>. Foto's en video's worden niet meegenomen, en wij hebben geen toegang tot de back-up. Gegevens die je in de app verwijdert, verdwijnen er bij de volgende back-up uit; zet je hem uit, dan vervangt de volgende back-up de bewaarde kopie door een lege.",
"Als je een nieuwe Android-telefoon instelt door rechtstreeks van de oude te kopiëren, kan Android alle gegevens van de app, inclusief foto's en video's, van telefoon naar telefoon kopiëren, ook als de back-up uitstaat.",
"Een cliënt, een onderzoek of de app verwijderen haalt die gegevens van het apparaat.",
                                 "Je bent zelf verantwoordelijk voor de cliëntgegevens die je invoert en voor het verkrijgen van de toestemming van je cliënten."]),
    ("Camera, foto's en video's", ["De camera wordt alleen gebruikt om de houding van een cliënt te fotograferen en, op Android, om de beweging te filmen. Foto's en video's die je importeert (op Android via de fotokiezer van het systeem) worden naar de app gekopieerd; de app ziet de rest van je fotobibliotheek niet.",
                                  "Op Android worden bewegingsvideo's opgenomen met de camera-app van je telefoon en met het eventuele geluid in postural.fit bewaard. De app gebruikt het geluid niet."]),
    ("Verwerking op het apparaat", ["De puntdetectie gebruikt het Vision-framework van Apple, en de optionele samenvatting van bevindingen gebruikt het model van Apple Intelligence op het apparaat. Beide draaien volledig op je apparaat.",
                                    "Op Android gebruiken puntdetectie, achtergrondverwijdering en gezichtsdetectie Google ML Kit, dat ook volledig op je apparaat draait; foto's en video's worden nooit geüpload."]),
    ("Delen en exporteren", ["Rapporten, afbeeldingen en data-exports verlaten de app alleen als je ze zelf deelt, naar de bestemming die je kiest. Gezichten worden standaard gepixeld in gedeelde pdf's en afbeeldingen, en altijd in de voor-en-na-afbeelding voor Instagram. Data-exports vervangen de namen van cliënten door een patiëntcode.",
        "Op Android kun je ook een bewegingsvideo delen. De app maakt een kopie met de punten erop getekend en zonder geluid, en pixelt standaard het gezicht van de cliënt (aan te passen bij Instellingen). Andere mensen in de video worden niet gepixeld; controleer de video voordat je hem deelt."]),
    ("Aankopen", ["Abonnementen worden door Apple verwerkt via de App Store. We ontvangen geen betaalgegevens. Zie het <a {APRIV}>privacybeleid van Apple</a>.",
                  "Op Android worden abonnementen door Google verwerkt via Google Play, en we ontvangen geen betaalgegevens. Zie het <a {GPRIV}>privacybeleid van Google</a>."]),
    ("Kinderen", ["De app is bedoeld voor professionals in zorg en fitness en is niet gericht op kinderen."]),
    ("Wijzigingen", ["Als dit beleid verandert, wordt de nieuwe versie met een nieuwe datum op deze pagina geplaatst."]),
    ("Contact", [f"Vragen? Mail naar <a {{MAIL}}>{MAIL}</a> of <a {{ISSUES}}>open een issue</a>."]),
  ],
  s_title="Support", s_lead="Vragen, fouten of ideeën? We helpen je graag.",
  support=[
    ("Contact", [f"<a {{ISSUES}}>Open een issue</a> op GitHub of mail naar <a {{MAIL}}>{MAIL}</a>. Vermeld je apparaat, de Android- of iOS-versie en wat er gebeurde. Stuur geen namen van cliënten, foto's of andere persoonsgegevens mee."]),
    ("Pro herstellen", ["Op Android komt Pro vanzelf terug: open de app op een telefoon die in Google Play is aangemeld met hetzelfde Google-account waarmee je je hebt geabonneerd.",
                        "Op iPhone en iPad open je het Pro-scherm en tik je op <strong>Herstel aankopen</strong>, aangemeld met hetzelfde Apple Account waarmee je je hebt geabonneerd."]),
    ("Abonnement beheren of opzeggen", ["Op Android open je in de app <strong>Instellingen › Abonnement beheren</strong>, of de Google Play-app › je profiel › <strong>Betalingen en abonnementen › Abonnementen</strong>. Voor terugbetalingen, zie de <a {GREFUND}>terugbetalingspagina van Google Play</a>.",
                                        "Op iPhone en iPad ga je naar <strong>Instellingen › je naam › Abonnementen</strong>, of zie de <a {AGUIDE}>handleiding van Apple</a>. Voor terugbetalingen gebruik je <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Universiteitscode en gratis maand", ["Studenten en docenten fysiotherapie kunnen een persoonlijke code voor een jaar Pro aanvragen: zie het <a {UNI}>onderwijsprogramma</a>. Op Android voer je hem in bij <strong>Instellingen › Upgraden naar Pro › Ik heb een universiteitscode</strong>.",
                                           "Wie ‘Wat mist er in de app?’ bij Instellingen beantwoordt, krijgt eenmalig een maand Pro."]),
    ("Overstappen op een nieuwe telefoon", ["Zet op Android de back-up aan bij Instellingen in de app voordat je overstapt: cliëntgegevens, onderzoeken en metingen komen terug als je de app met hetzelfde Google-account op de nieuwe telefoon installeert. Daarvoor zijn een schermvergrendeling en Google-back-up in de Android-instellingen nodig. Foto's en video's worden niet meegenomen, dus deel de rapporten die je nodig hebt ook als pdf.",
                                            "Op iPhone en iPad gaan de gegevens mee met de back-up via iCloud of de computer als je die op een nieuw apparaat terugzet. De app verwijderen verwijdert de gegevens."]),
    ("De punten kloppen niet", ["De automatische punten zijn een startpunt. Zorg voor goed licht, een rustige achtergrond en een foto van het hele lichaam met de camera waterpas, en sleep elk punt naar de juiste plek voordat je de metingen afleest."]),
    ("Privacy", ["De gegevens van je cliënten verlaten je apparaat nooit, tenzij je ze deelt of de back-up aanzet. Zie het <a {PRIV}>privacybeleid</a>."]),
  ],
),
"pl": dict(
  nav=("Funkcje", "Ceny", "Prywatność"), home="Strona główna", terms="Warunki korzystania", support_l="Pomoc", privacy_l="Prywatność",
  p_title="Polityka prywatności", p_h1="Polityka <em>prywatności</em>", p_lead="Dane Twoich klientów zostają na Twoim urządzeniu, chyba że utworzysz ich kopię zapasową. Nigdy ich nie widzimy.",
  updated="<strong>Ostatnia aktualizacja:</strong> 24 grudnia 2026",
  note="To jest tłumaczenie. W razie rozbieżności obowiązuje <a {EN}>wersja angielska</a>.",
  privacy=[
    ("Jakie dane zbieramy", ["Tylko to, co sam zdecydujesz się wysłać: odpowiedź w opcjonalnym formularzu opinii albo kod uczelniany wpisany na Androidzie (o obu piszemy niżej). postural.fit nie ma konta, logowania, analityki, reklam ani śledzenia. Aplikacja nigdy nie wysyła danych Twoich klientów, zdjęć, filmów ani wyników badań do nas ani do osób trzecich, chyba że włączysz opcjonalną kopię zapasową Google na Androidzie (patrz niżej).",
                             "Na Androidzie biblioteki Google ML Kit, których aplikacja używa na urządzeniu, mogą wysyłać do Google ograniczone dane diagnostyczne (takie jak model urządzenia, wersje aplikacji i bibliotek, wydajność i błędy), aby nadal działać. Nigdy nie obejmuje to zdjęć, filmów, danych klientów ani wyników badań. Zobacz <a {ML}>warunki ML Kit</a>."]),
    ("Formularz opinii", ["W Ustawieniach opcja „Czego brakuje w aplikacji?” pozwala wysłać nam pisemną odpowiedź. Tylko gdy dotkniesz Wyślij, aplikacja wysyła Twoją odpowiedź wraz z platformą (iOS lub Android), wersją aplikacji i jej językiem do należącego do nas Formularza Google. Nic więcej nie jest wysyłane: żadne dane klientów, zdjęcia, filmy, wyniki badań, identyfikatory urządzenia ani dane kontaktowe, a odpowiedź nie jest powiązana z Tobą ani z Twoim urządzeniem. Nie wpisuj w niej danych osobowych ani danych klientów.",
                          "Formularze Google przechowują odpowiedzi w naszym imieniu, zgodnie z <a {GPRIV}>Polityką prywatności Google</a>. Czytamy je tylko po to, by ulepszać aplikację, i nikomu ich nie udostępniamy. Aby usunąć odpowiedź, wyślij nam e-mail z jej treścią.",
                          "Wysłanie odpowiedzi włącza Pro za darmo na 30 dni, jednorazowo; data końcowa jest przechowywana tylko na Twoim urządzeniu."]),
    ("Program dla uczelni", ["Gdy wpisujesz kod uczelniany na Androidzie, aplikacja wysyła nam kod i losowy identyfikator utworzony tylko w tym celu, abyśmy mogli sprawdzić, czy kod jest ważny i czy nikt inny go nie użył. Nie są z nimi wysyłane dane klientów, zdjęcia, filmy ani wyniki badań. Kod jest osobisty, więc możemy ustalić, że Twój został użyty.",
        "Google Firestore przechowuje dla nas kod, identyfikator i datę użycia na serwerach w Brazylii, zgodnie z <a {GPRIV}>Polityką prywatności Google</a>. Używamy ich tylko do prowadzenia programu i usuwamy na prośbę. Data końca darmowego roku jest przechowywana tylko na Twoim urządzeniu. Na iPhonie i iPadzie kody wydaje i sprawdza Apple.",
        "Jeśli poprosisz o kod przez nasz formularz zgłoszeniowy (Formularze Google), imię i nazwisko, e-mail, uczelnię i kierunek wykorzystujemy tylko do wysłania kodu i prowadzenia programu, a na prośbę je usuwamy."]),
    ("Dane przechowywane na urządzeniu", ["Karty klientów (imię i nazwisko, płeć oraz opcjonalnie wzrost, waga i data urodzenia), zdjęcia i filmy z badań, punkty anatomiczne, diagramy bólu, podpisane zgody, ustawienia i utworzone raporty są przechowywane na Twoim urządzeniu, w aplikacji. Na iPhonie i iPadzie liczba klientów utworzonych w wersji darmowej jest zapisywana w pęku kluczy urządzenia; na Androidzie w prywatnej pamięci aplikacji.",
                                          "Na iPhonie i iPadzie kopie zapasowe urządzenia (iCloud lub komputer) mogą zawierać te dane, zgodnie z warunkami Apple. Na Androidzie aplikacja ma opcjonalną kopię zapasową, domyślnie wyłączoną. Jeśli włączysz ją w Ustawieniach, karty klientów, badania, pomiary, podpisane zgody i ustawienia trafią do kopii zapasowej Google na Twoim własnym koncie, zaszyfrowane metodą end-to-end, zgodnie z <a {GPRIV}>Polityką prywatności Google</a>. Zdjęcia i filmy nie są uwzględniane, a my nie mamy dostępu do kopii. Dane usunięte w aplikacji znikają z niej przy następnej kopii, a po wyłączeniu następna kopia zastąpi zapisaną pustą.",
"Gdy konfigurujesz nowy telefon z Androidem, kopiując dane bezpośrednio ze starego, Android może skopiować wszystkie dane aplikacji, w tym zdjęcia i filmy, z telefonu na telefon, nawet przy wyłączonej kopii zapasowej.",
"Usunięcie klienta, badania lub aplikacji usuwa te dane z urządzenia.",
                                          "Odpowiadasz za wprowadzane dane klientów i za uzyskanie ich zgody."]),
    ("Aparat, zdjęcia i filmy", ["Aparat służy wyłącznie do fotografowania postawy klienta, a na Androidzie także do filmowania jego ruchu. Importowane zdjęcia i filmy (na Androidzie przez systemowy selektor zdjęć) są kopiowane do aplikacji; aplikacja nie widzi reszty Twojej galerii.",
                                  "Na Androidzie filmy ruchu są nagrywane aplikacją aparatu w telefonie i zapisywane w postural.fit z dźwiękiem, jeśli go zawierają. Aplikacja nie używa dźwięku."]),
    ("Przetwarzanie na urządzeniu", ["Wykrywanie punktów anatomicznych korzysta z frameworka Vision firmy Apple, a opcjonalne podsumowanie obserwacji z modelu Apple Intelligence działającego na urządzeniu. Oba działają w całości na Twoim urządzeniu.",
                                     "Na Androidzie wykrywanie punktów, usuwanie tła i wykrywanie twarzy korzystają z Google ML Kit, który również działa w całości na Twoim urządzeniu; zdjęcia i filmy nigdy nie są wysyłane."]),
    ("Udostępnianie i eksport", ["Raporty, obrazy i eksporty danych opuszczają aplikację tylko wtedy, gdy sam je udostępnisz, w wybrane przez siebie miejsce. Twarze są domyślnie rozmywane w udostępnianych plikach PDF i obrazach, a zawsze na obrazie przed i po przygotowanym na Instagram. Eksporty danych zastępują imiona i nazwiska klientów kodem pacjenta.",
        "Na Androidzie możesz też udostępnić film ruchu. Aplikacja tworzy kopię z narysowanymi punktami i bez dźwięku oraz domyślnie pikseluje twarz klienta (można to zmienić w Ustawieniach). Inne osoby widoczne na filmie nie są pikselowane; sprawdź film przed udostępnieniem."]),
    ("Zakupy", ["Subskrypcje obsługuje Apple w App Store. Nie otrzymujemy żadnych danych płatniczych. Zobacz <a {APRIV}>Politykę prywatności Apple</a>.",
                "Na Androidzie subskrypcje obsługuje Google w Google Play, a my nie otrzymujemy danych płatniczych. Zobacz <a {GPRIV}>Politykę prywatności Google</a>."]),
    ("Dzieci", ["Aplikacja jest przeznaczona dla specjalistów z zakresu zdrowia i fitnessu i nie jest skierowana do dzieci."]),
    ("Zmiany", ["Jeśli ta polityka się zmieni, nowa wersja zostanie opublikowana na tej stronie z nową datą."]),
    ("Kontakt", [f"Masz pytania? Napisz na <a {{MAIL}}>{MAIL}</a> lub <a {{ISSUES}}>zgłoś problem</a>."]),
  ],
  s_title="Pomoc", s_lead="Pytania, błędy lub pomysły? Chętnie pomożemy.",
  support=[
    ("Kontakt", [f"<a {{ISSUES}}>Zgłoś problem</a> na GitHubie lub napisz na <a {{MAIL}}>{MAIL}</a>. Podaj swoje urządzenie, wersję Androida lub iOS i opisz, co się stało. Nie dołączaj imion i nazwisk klientów, zdjęć ani innych danych osobowych."]),
    ("Przywracanie Pro", ["Na Androidzie Pro wraca samo: otwórz aplikację na telefonie zalogowanym w Google Play na to samo konto Google, którym wykupiono subskrypcję.",
                          "Na iPhonie i iPadzie otwórz ekran Pro i dotknij <strong>Przywróć zakupy</strong>, będąc zalogowanym na to samo konto Apple, którym wykupiono subskrypcję."]),
    ("Zarządzanie subskrypcją i jej anulowanie", ["Na Androidzie otwórz w aplikacji <strong>Ustawienia › Zarządzaj subskrypcją</strong> albo aplikację Google Play › swój profil › <strong>Płatności i subskrypcje › Subskrypcje</strong>. W sprawie zwrotów zobacz <a {GREFUND}>stronę zwrotów Google Play</a>.",
                                                  "Na iPhonie i iPadzie przejdź do <strong>Ustawienia › Twoje imię i nazwisko › Subskrypcje</strong> lub zobacz <a {AGUIDE}>instrukcję Apple</a>. Zwrot zgłosisz na <a {AREFUND}>reportaproblem.apple.com</a>."]),
    ("Kod uczelniany i darmowy miesiąc", ["Studenci i wykładowcy fizjoterapii mogą poprosić o osobisty kod na rok Pro: zobacz <a {UNI}>program dla uczelni</a>. Na Androidzie wpisz go w <strong>Ustawienia › Przejdź na Pro › Mam kod uczelniany</strong>.",
                                          "Odpowiedź na „Czego brakuje w aplikacji?” w Ustawieniach włącza Pro na miesiąc, jednorazowo."]),
    ("Zmiana telefonu", ["Na Androidzie przed zmianą włącz kopię zapasową w Ustawieniach aplikacji: karty klientów, badania i pomiary wrócą, gdy zainstalujesz aplikację na nowym telefonie z tym samym kontem Google. Potrzebna jest blokada ekranu i kopia zapasowa Google włączona w ustawieniach Androida. Zdjęcia i filmy nie są uwzględniane, dlatego potrzebne raporty udostępnij też jako PDF.",
                         "Na iPhonie i iPadzie dane przenoszą się z kopią zapasową iCloud lub komputera, gdy przywrócisz ją na nowym urządzeniu. Usunięcie aplikacji usuwa dane."]),
    ("Punkty są w złym miejscu", ["Automatyczne punkty to punkt wyjścia. Zadbaj o dobre światło, gładkie tło i zdjęcie całej sylwetki z wypoziomowanym aparatem, a przed odczytaniem pomiarów przeciągnij każdy punkt na właściwe miejsce."]),
    ("Prywatność", ["Dane Twoich klientów nigdy nie opuszczają urządzenia, chyba że je udostępnisz lub włączysz kopię zapasową. Zobacz <a {PRIV}>politykę prywatności</a>."]),
  ],
),
}


def page(l, kind, uni_path, guide_path, guide_label):
    t = T[l]
    path = (PRIV if kind == "privacy" else SUP)[l]
    up = "../" * path.count("/")
    home = up + BASE[l] or "./"
    links = dict(LINKS, **{"{GREFUND}": f'href="https://support.google.com/googleplay/answer/2479637?hl={l}"',
                           "{UNI}": f'href="{up}{uni_path}"', "{PRIV}": f'href="{up}{PRIV[l]}"', "{EN}": f'href="{up}{PRIV["en"]}"'})

    def fill(s):
        for k, v in links.items():
            s = s.replace(k, v)
        return s

    secs = t["privacy"] if kind == "privacy" else t["support"]
    body = "\n".join(f"  <h2>{h}</h2>\n" + "\n".join(f"  <p>{fill(p)}</p>" for p in ps) for h, ps in secs)
    if kind == "privacy":
        top = f"  <p>{t['updated']}</p>\n" + (f"  <p><em>{fill(t['note'])}</em></p>\n" if t["note"] else "")
        title, h1, lead = t["p_title"], t["p_h1"], t["p_lead"]
    else:
        top, title, h1, lead = "", t["s_title"], t["s_title"], t["s_lead"]
    all_paths = PRIV if kind == "privacy" else SUP
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{all_paths[k]}">' for k in ORDER)
    langs = "".join(f'<a href="{up}{all_paths[k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == l else "") + f">{NAMES[k]}</a>" for k in ORDER)
    head_js = _lang.redirect({k: up + all_paths[k] for k in ORDER if k != "en"}) + "\n" if l == "en" else ""
    other = (f'<a href="{up}{SUP[l]}">{t["support_l"]}</a>' if kind == "privacy" else f'<a href="{up}{PRIV[l]}">{t["privacy_l"]}</a>')
    return f"""<!doctype html>
<html lang="{"pt-BR" if l == "pt" else l}">
<head>
<meta charset="utf-8">
{head_js}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · postural.fit</title>
<link rel="canonical" href="{SITE}{path}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{all_paths["en"]}">
<meta name="theme-color" content="#0B1F2A">
<link rel="icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>

<header class="hero" style="padding-bottom:56px">
  <div class="wrap">
    <nav>
      <a class="brand" href="{home}"><img src="{up}mark.png" alt=""><span>postural<b>.</b>fit</span></a>
      <div class="links"><a href="{home}#features">{t["nav"][0]}</a><a href="{home}#pricing">{t["nav"][1]}</a><a href="{up}{PRIV[l]}">{t["nav"][2]}</a></div>
      <details class="lang"><summary aria-label="Language">🌐 {l.upper()}</summary><div>{langs}</div></details>
    </nav>
    <h1 style="margin-top:48px">{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</header>

<main class="doc">
{top}{body}
</main>

<footer>
  <div class="wrap">
    <span>© 2026 postural<span class="dot">.</span>fit</span>
    <span>
      <a href="{home}">{t["home"]}</a>
      {other}
      <a href="{TERMS}">{t["terms"]}</a>
      <a href="{up}{guide_path}">{guide_label}</a>
    </span>
  </div>
  <div class="wrap langs">{langs}</div>
  <div class="wrap langs">{_lang.social(l)}</div>
</footer>
{_lang.REMEMBER}
</body>
</html>
"""


def build(uni_paths, guide_paths, guide_labels):
    for l in ORDER:
        for kind in ("privacy", "support"):
            out = ROOT / (PRIV if kind == "privacy" else SUP)[l] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page(l, kind, uni_paths[l], guide_paths[l], guide_labels[l]))
            print("wrote", out.relative_to(ROOT))
