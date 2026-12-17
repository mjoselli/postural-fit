#!/usr/bin/env python3
"""Article: the 5 posture angles worth measuring (en/pt/es, the languages with a social account), from the 17/12
carousel, whose slides are the figures. Every definition matches the app (PostureCore/Metrics/PostureMetrics.swift and
Thresholds.swift): change them together. Called by _build.py with its texts (T) for the CTA, footer and disclaimer."""
import json
from pathlib import Path

import _lang
import _build_legal
from _build_uni import GUIDE, GUIDE_LABEL, PATH as UNI_PATH

ROOT = Path(__file__).parent
SITE = "https://mjoselli.github.io/postural-fit/"
PLAY = "https://play.google.com/store/apps/details?id=fit.postural.app"
PATH = {"en": "posture-angles/", "pt": "angulos-posturais/", "es": "es/angulos-posturales/"}
ORDER = list(PATH)
NAMES = {"en": "English", "pt": "Português", "es": "Español"}
SLIDES = "social/2026-12-17-angulos"  # 2.jpg … 6.jpg: one slide per angle, in the order of "angles" below

STYLE = """<style>
  .article { max-width: 46rem; }
  .article p, .article li { color: var(--muted); }
  .article p { margin-bottom: 14px; }
  .article h2 { margin-top: 56px; }
  .article .view { color: var(--lime); font-weight: 700; margin: -6px 0 14px; }
  .article figure { margin: 20px 0 24px; }
  .article figure img { width: 100%; max-width: 420px; border-radius: 20px; display: block; }
  .article dl { display: grid; grid-template-columns: max-content 1fr; gap: 8px 16px; margin: 0 0 16px; }
  .article dt { font-weight: 700; } .article dd { margin: 0; color: var(--muted); }
  .article ol.toc { padding-left: 1.2rem; display: grid; gap: 6px; }
  .cta-band { text-align: center; }
</style>"""

A = {
"en": dict(
  title="5 posture angles to measure from a photo: CVA, pelvic tilt, Q-angle, shoulders, rearfoot | postural.fit",
  desc="How to measure the craniovertebral angle (CVA), sagittal pelvic tilt, Q-angle, shoulder level and rearfoot angle from posture photos: landmarks, view, what the number shows, and how postural.fit measures each one.",
  h1="5 posture angles worth measuring <em>from a photo</em>",
  lead="Writing “forward head” in the notes doesn't show progress. A number does. These five angles come straight from posture photos and can be compared session by session.",
  toc="In this article", labels=("View", "Landmarks", "What it shows", "In postural.fit"),
  angles=[
    ("cva", "Craniovertebral angle (CVA)", "Side view",
     "C7 spinous process and the tragus of the ear.",
     "The angle between the line from C7 to the tragus and the horizontal. The smaller the angle, the further forward the head sits.",
     "Measured on each side photo and averaged when there are two. Flagged below 50° by default; cut-offs in the literature range from about 48° to 53°, and you can set your own in Settings.",
     "Keep the camera at mid-torso height and the client in a relaxed stance: correcting the posture for the photo changes the CVA more than anything else."),
    ("pelvic-tilt", "Sagittal pelvic tilt", "Side view",
     "ASIS and PSIS.",
     "The line from PSIS to ASIS against the horizontal. Positive when the ASIS is lower than the PSIS (anterior tilt), negative when it is higher (posterior tilt).",
     "Shown for reference only, without a flag: the value depends on each person's pelvic anatomy, so it is most useful compared with the same client over time.",
     "The ASIS and PSIS aren't visible in a photo, so you place them by hand. Palpate and mark them with a small sticker before the photo."),
    ("q-angle", "Q-angle", "Front view",
     "ASIS, centre of the patella and tibial tuberosity.",
     "The angle between the line from the ASIS to the centre of the patella and the line from the patella to the tibial tuberosity. Positive towards valgus, negative towards varus.",
     "Measured for each knee on the front photo, for reference only.",
     "Feet hip-width apart and pointing forward: turned-out feet change the Q-angle. Shorts that leave the knees and the tibial tuberosity visible."),
    ("shoulder-level", "Shoulder level", "Front view (and back view)",
     "Right and left AC joint, at the lateral edge of the shoulder.",
     "The tilt of the line between the two shoulders against the horizontal. A few degrees already show up clearly in a before and after.",
     "Measured on the front and back photos. Flagged from 2° by default.",
     "Phone level and square to the wall: a tilted phone tilts every frontal angle. postural.fit's shutter waits until the phone is level."),
    ("rearfoot", "Rearfoot angle", "Back view, lower legs",
     "Middle of the calf, the Achilles tendon and the heel.",
     "The bend of the line from the calf through the Achilles tendon to the heel. Positive is valgus, negative is varus.",
     "Measured for each foot on a close-up of the lower legs from behind. Read as neutral from −2° to 6° (valgus limit editable in Settings), because a few degrees of valgus are normal when standing.",
     "Phone on the floor or a low tripod, 40–60 cm behind the heels, barefoot or on insoles, trousers rolled up to mid-calf."),
  ],
  why_h="Why measure instead of describe", why=[
    "A description like “anterior pelvic tilt” can't tell you whether session 8 is better than session 1. An angle measured the same way each time can.",
    "Photo angles are 2D estimates: camera height, distance and where the points sit all change the number. What makes them useful is repeating the photo the same way and comparing the same client with themselves.",
  ],
  guide="For the full setup (distance, camera height, clothing, background), see the",
  app_h="Measure all five in one exam",
  app="postural.fit places the anatomical points on each photo, lets you drag them into place, and calculates these five angles along with 25 more, a before and after comparison, and a PDF report. Free on Android.",
),
"pt": dict(
  title="5 ângulos posturais para medir na foto: CVA, inclinação pélvica, ângulo Q, ombros, retropé | postural.fit",
  desc="Como medir o ângulo craniovertebral (CVA), a inclinação pélvica sagital, o ângulo Q, o nivelamento dos ombros e o ângulo do retropé em fotos posturais: pontos, vista, o que o número mostra e como o postural.fit mede cada um.",
  h1="5 ângulos posturais para medir <em>na foto</em>",
  lead="Anotar “cabeça anteriorizada” não mostra evolução. Um número mostra. Estes cinco ângulos saem direto das fotos posturais e dá para compará-los sessão a sessão.",
  toc="Neste artigo", labels=("Vista", "Pontos", "O que mostra", "No postural.fit"),
  angles=[
    ("cva", "Ângulo craniovertebral (CVA)", "Vista lateral",
     "Processo espinhoso de C7 e trago da orelha.",
     "O ângulo entre a linha de C7 ao trago e a horizontal. Quanto menor o ângulo, mais a cabeça está à frente.",
     "Medido em cada foto lateral e, havendo duas, a média das duas. O alerta padrão é abaixo de 50°; na literatura os pontos de corte vão de cerca de 48° a 53°, e você define o seu nos Ajustes.",
     "Câmera na altura do meio do tronco e cliente em postura natural: corrigir a postura para a foto muda o CVA mais do que qualquer outra coisa."),
    ("inclinacao-pelvica", "Inclinação pélvica sagital", "Vista lateral",
     "EIAS e EIPS.",
     "A linha da EIPS à EIAS contra a horizontal. Positiva quando a EIAS está mais baixa que a EIPS (anteversão), negativa quando está mais alta (retroversão).",
     "Aparece só como referência, sem alerta: o valor depende da anatomia da pelve de cada pessoa, então serve mais para comparar o mesmo cliente ao longo do tempo.",
     "EIAS e EIPS não aparecem na foto, então você posiciona os pontos à mão. Palpe e marque com um adesivo pequeno antes da foto."),
    ("angulo-q", "Ângulo Q", "Vista anterior",
     "EIAS, centro da patela e tuberosidade da tíbia.",
     "O ângulo entre a linha da EIAS ao centro da patela e a linha da patela à tuberosidade da tíbia. Positivo para o valgo, negativo para o varo.",
     "Medido em cada joelho na foto de frente, como referência.",
     "Pés na largura do quadril e apontando para a frente: pés virados para fora mudam o ângulo Q. Short que deixe os joelhos e a tuberosidade da tíbia à mostra."),
    ("nivelamento-ombros", "Nivelamento dos ombros", "Vista anterior (e posterior)",
     "Articulação acromioclavicular (AC) direita e esquerda, na borda lateral do ombro.",
     "A inclinação da linha entre os dois ombros em relação à horizontal. Poucos graus já aparecem bem num antes e depois.",
     "Medido nas fotos de frente e de costas. O alerta padrão é a partir de 2°.",
     "Celular nivelado e paralelo à parede: celular torto entorta todos os ângulos frontais. O disparador do postural.fit espera o celular ficar nivelado."),
    ("retrope", "Ângulo do retropé", "Vista posterior, pernas",
     "Meio da panturrilha, tendão de Aquiles e calcanhar.",
     "A angulação da linha da panturrilha, passando pelo tendão de Aquiles, até o calcanhar. Positivo é valgo, negativo é varo.",
     "Medido em cada pé numa foto de perto das pernas, por trás. Lido como neutro de −2° a 6° (o limite do valgo muda nos Ajustes), porque alguns graus de valgo são normais em pé.",
     "Celular no chão ou num tripé baixo, 40–60 cm atrás dos calcanhares, descalço ou sobre a palmilha, calça dobrada até o meio da panturrilha."),
  ],
  why_h="Por que medir em vez de descrever", why=[
    "Uma descrição como “anteversão pélvica” não diz se a sessão 8 está melhor que a sessão 1. Um ângulo medido sempre do mesmo jeito diz.",
    "Ângulos em foto são estimativas em 2D: altura da câmera, distância e posição dos pontos mudam o número. O que os torna úteis é repetir a foto do mesmo jeito e comparar o cliente com ele mesmo.",
  ],
  guide="Para a montagem completa (distância, altura da câmera, roupa, fundo), veja o",
  app_h="Os cinco numa sessão só",
  app="O postural.fit posiciona os pontos anatômicos em cada foto, deixa você arrastá-los para o lugar e calcula estes cinco ângulos e mais 25, com comparação antes e depois e relatório em PDF. Grátis no Android.",
),
"es": dict(
  title="5 ángulos posturales para medir en la foto: CVA, inclinación pélvica, ángulo Q, hombros, retropié | postural.fit",
  desc="Cómo medir el ángulo craneovertebral (CVA), la inclinación pélvica sagital, el ángulo Q, la nivelación de los hombros y el ángulo del retropié en fotos posturales: puntos, vista, qué muestra el número y cómo lo mide postural.fit.",
  h1="5 ángulos posturales para medir <em>en la foto</em>",
  lead="Anotar “cabeza adelantada” no muestra la evolución. Un número sí. Estos cinco ángulos salen directamente de las fotos posturales y se pueden comparar sesión a sesión.",
  toc="En este artículo", labels=("Vista", "Puntos", "Qué muestra", "En postural.fit"),
  angles=[
    ("cva", "Ángulo craneovertebral (CVA)", "Vista lateral",
     "Apófisis espinosa de C7 y trago de la oreja.",
     "El ángulo entre la línea de C7 al trago y la horizontal. Cuanto menor es el ángulo, más adelantada está la cabeza.",
     "Se mide en cada foto lateral y, si hay dos, se promedian. La alerta por defecto es por debajo de 50°; en la literatura los puntos de corte van de unos 48° a 53°, y puedes fijar el tuyo en Ajustes.",
     "Cámara a la altura de la mitad del tronco y cliente en postura natural: corregir la postura para la foto cambia el CVA más que cualquier otra cosa."),
    ("inclinacion-pelvica", "Inclinación pélvica sagital", "Vista lateral",
     "EIAS y EIPS.",
     "La línea de la EIPS a la EIAS respecto a la horizontal. Positiva cuando la EIAS está más baja que la EIPS (anteversión), negativa cuando está más alta (retroversión).",
     "Se muestra solo como referencia, sin alerta: el valor depende de la anatomía de la pelvis de cada persona, así que sirve más para comparar al mismo cliente a lo largo del tiempo.",
     "La EIAS y la EIPS no se ven en la foto, así que colocas los puntos a mano. Pálpalas y márcalas con una pegatina pequeña antes de la foto."),
    ("angulo-q", "Ángulo Q", "Vista anterior",
     "EIAS, centro de la rótula y tuberosidad tibial.",
     "El ángulo entre la línea de la EIAS al centro de la rótula y la línea de la rótula a la tuberosidad tibial. Positivo hacia valgo, negativo hacia varo.",
     "Se mide en cada rodilla en la foto de frente, como referencia.",
     "Pies a la anchura de la cadera y mirando al frente: los pies girados hacia fuera cambian el ángulo Q. Pantalón corto que deje ver las rodillas y la tuberosidad tibial."),
    ("nivelacion-hombros", "Nivelación de los hombros", "Vista anterior (y posterior)",
     "Articulación acromioclavicular (AC) derecha e izquierda, en el borde lateral del hombro.",
     "La inclinación de la línea entre los dos hombros respecto a la horizontal. Pocos grados ya se ven claramente en un antes y después.",
     "Se mide en las fotos de frente y de espalda. La alerta por defecto es a partir de 2°.",
     "Teléfono nivelado y paralelo a la pared: un teléfono inclinado inclina todos los ángulos frontales. El disparador de postural.fit espera a que el teléfono esté nivelado."),
    ("retropie", "Ángulo del retropié", "Vista posterior, piernas",
     "Mitad de la pantorrilla, tendón de Aquiles y talón.",
     "La angulación de la línea de la pantorrilla, pasando por el tendón de Aquiles, hasta el talón. Positivo es valgo, negativo es varo.",
     "Se mide en cada pie en una foto de cerca de las piernas, por detrás. Se lee como neutro de −2° a 6° (el límite del valgo se cambia en Ajustes), porque unos grados de valgo son normales de pie.",
     "Teléfono en el suelo o en un trípode bajo, a 40–60 cm detrás de los talones, descalzo o sobre la plantilla, pantalón remangado hasta media pantorrilla."),
  ],
  why_h="Por qué medir en lugar de describir", why=[
    "Una descripción como “anteversión pélvica” no dice si la sesión 8 está mejor que la sesión 1. Un ángulo medido siempre de la misma forma sí.",
    "Los ángulos en foto son estimaciones en 2D: la altura de la cámara, la distancia y la posición de los puntos cambian el número. Lo que los hace útiles es repetir la foto de la misma forma y comparar al cliente consigo mismo.",
  ],
  guide="Para la configuración completa (distancia, altura de la cámara, ropa, fondo), consulta la",
  app_h="Los cinco en una sola sesión",
  app="postural.fit coloca los puntos anatómicos en cada foto, te deja arrastrarlos a su sitio y calcula estos cinco ángulos y 25 más, con comparación antes y después e informe en PDF. Gratis en Android.",
),
}


def page(l, h):
    a = A[l]
    up = "../" * PATH[l].count("/")
    home_url = up + ("" if l == "en" else f"{l}/")
    play = f"{PLAY}&amp;hl={l}&amp;referrer=utm_source%3Dsite%26utm_medium%3Dangles_{l}"
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{PATH[k]}">' for k in ORDER)
    langs = "".join(f'<a href="{up}{PATH[k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == l else "") + f">{NAMES[k]}</a>" for k in ORDER)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": a["h1"].replace("<em>", "").replace("</em>", ""),
                     "description": a["desc"], "inLanguage": l, "url": SITE + PATH[l], "image": f"{SITE}{SLIDES}/{l}/1.jpg",
                     "datePublished": "2026-12-17", "author": {"@type": "Organization", "name": "postural.fit", "url": SITE},
                     "publisher": {"@type": "Organization", "name": "postural.fit", "sameAs": _lang.social_urls(l)}},
                    ensure_ascii=False, indent=2)
    toc = "\n".join(f'      <li><a href="#{i}">{t}</a></li>' for i, t, *_ in a["angles"])
    v, pts, shows, app = a["labels"]
    sections = "\n".join(f"""    <h2 id="{i}">{n + 1}. {t}</h2>
    <p class="view">{view}</p>
    <figure><img src="{up}{SLIDES}/{l}/{n + 2}.jpg" alt="{t}: {landmarks}" width="420" height="525" loading="lazy"></figure>
    <dl><dt>{pts}</dt><dd>{landmarks}</dd><dt>{shows}</dt><dd>{what}</dd><dt>{app}</dt><dd>{how}</dd></dl>
    <p>💡 {tip}</p>""" for n, (i, t, view, landmarks, what, how, tip) in enumerate(a["angles"]))
    why = "\n".join(f"    <p>{p}</p>" for p in a["why"])
    f1, _, f3 = h["foot"]
    head_js = _lang.redirect({k: up + PATH[k] for k in ORDER if k != "en"}) + "\n" if l == "en" else ""
    return f"""<!doctype html>
<html lang="{"pt-BR" if l == "pt" else l}">
<head>
<meta charset="utf-8">
{head_js}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a["title"]}</title>
<meta name="description" content="{a["desc"]}">
<link rel="canonical" href="{SITE}{PATH[l]}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}{PATH["en"]}">
<meta name="theme-color" content="#0B1F2A">
<meta property="og:type" content="article">
<meta property="og:title" content="{a["title"].split(" | ")[0]}">
<meta property="og:description" content="{a["desc"]}">
<meta property="og:url" content="{SITE}{PATH[l]}">
<meta property="og:image" content="{SITE}{SLIDES}/{l}/1.jpg">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
{STYLE}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav>
      <a class="brand" href="{home_url or "./"}"><img src="{up}mark.png" alt=""><span>postural<b>.</b>fit</span></a>
      <details class="lang"><summary aria-label="Language">🌐 {l.upper()}</summary><div>{langs}</div></details>
    </nav>
    <h1>{a["h1"]}</h1>
    <p class="lead">{a["lead"]}</p>
  </div>
</header>

<section>
  <div class="wrap article">
    <h3>{a["toc"]}</h3>
    <ol class="toc">
{toc}
    </ol>
{sections}
    <h2>{a["why_h"]}</h2>
{why}
    <p>{a["guide"]} <a href="{up}{GUIDE[l]}">{GUIDE_LABEL[l].lower() if l != "en" else GUIDE_LABEL[l]}</a>.</p>
  </div>
</section>

<section class="cta-band" style="padding-top:0">
  <div class="wrap">
    <h2>{a["app_h"]}</h2>
    <p class="sub" style="margin:0 auto">{a["app"]}</p>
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
      <a href="{up}{_build_legal.PRIV[l]}">{f1}</a>
      <a href="{up}{_build_legal.SUP[l]}">{f3}</a>
      <a href="{up}{GUIDE[l]}">{GUIDE_LABEL[l]}</a>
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
