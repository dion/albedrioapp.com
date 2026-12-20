#!/usr/bin/env python3
"""Writes the three language pages of smallomens.com from one template.

  python3 build.py

English is the root (/), Spanish is /es/ and Brazilian Portuguese is /pt/; /en/ only redirects to /.
albedrioapp.com redirects here (a Cloudflare redirect rule), with its root going to /es/. The text follows the store listing
(astrology-tarot-app/store-listing.md): keep to what the app really does.

The privacy policy, terms and delete-account page (Spanish and English on one page each) are written in legal/ as
body fragments, with the title in the first-line comment; this wraps them in the site's header and footer at
/privacy.html, /terms.html and /delete-account.html. They were copied from dion.github.io/astrotarot/ on
2026-12-19, because Google's branding check doesn't accept github.io addresses.
"""
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://smallomens.com"
LEGAL = ""
EMAIL = "support@dionyang.com"
LANGS = [("en", "/", "English"), ("es", "/es/", "Español"), ("pt", "/pt/", "Português")]

PAGES = {
    "es": dict(
        name="Albedrío",
        title="Albedrío · Small Omens",
        description="Carta natal, lecturas de tarot y un diario de sueños, emociones e intenciones. Para Android, iPhone y Mac.",
        eyebrow="Astrología · Tarot · Matriz del Destino",
        lead="Carta natal, lecturas de tarot y un diario de sueños, emociones e intenciones.",
        intro=[
            "Albedrío reúne astrología, tarot y la Matriz del Destino en un solo lugar, tranquilo y privado.",
            "En inglés se llama Small Omens y en portugués, Bom Presságio.",
        ],
        chips=["Pronto en App Store y Google Play", "Android · iPhone · Mac"],
        shots=["Carta natal", "Lectura de tarot", "Diario"],
        features_title="Todo lo que trae",
        features=[
            ("Tu carta natal", ["Planetas, casas, ascendente y medio cielo, aspectos, nodos lunares, Quirón y Lilith",
                                "El cielo de hoy y cómo toca tu carta", "Compatibilidad entre dos cartas",
                                "Varios sistemas de casas y el zodíaco sideral"]),
            ("Tarot", ["El mazo Rider–Waite–Smith completo, 78 cartas que barajas y eliges tú",
                       "Seis tiradas, de la carta del día a la Cruz Celta",
                       "Registra las lecturas que haces con tu propio mazo"]),
            ("Matriz del Destino", ["El diagrama de tu matriz a partir de tu fecha de nacimiento",
                                    "El significado de cada posición, según el método de Natalia Ladini"]),
            ("Diario", ["Cada lectura se guarda, con tus notas", "Anota sueños, emociones e intenciones",
                        "Mira qué cartas y emociones aparecen más"]),
            ("Biblioteca", ["Una página para cada carta, con su significado al derecho y al revés",
                            "Correspondencias de la Golden Dawn"]),
            ("Privada desde el inicio", ["Funciona sin cuenta; tus cartas y lecturas se quedan en tu teléfono",
                                         "Inicia sesión con Google o Apple solo para sincronizar", "Sin anuncios"]),
        ],
        plans_title="Gratis y Premium",
        free=("Gratis", "Tu carta natal completa, el cielo de hoy, una lectura de tres cartas al día, los 22 arcanos mayores y parte de la matriz."),
        premium=("Premium", "Todas las tiradas, lecturas ilimitadas, el diario, los tránsitos personales, la compatibilidad, la matriz completa, los arcanos menores y la sincronización entre tu teléfono, tableta y computadora."),
        price_note="Mensual, o anual con 7 días de prueba gratis. Cancela cuando quieras desde tu cuenta de App Store o Google Play.",
        quote="Albedrío es para la reflexión y el entretenimiento. No predice el futuro ni es un consejo de salud, dinero o leyes.",
        privacy="Política de privacidad", terms="Términos de uso", delete="Eliminar cuenta",
        languages="Disponible en español, inglés y portugués de Brasil.",
        lang_label="Idioma",
    ),
    "en": dict(
        name="Small Omens",
        title="Small Omens",
        description="Natal chart, tarot readings and a journal for dreams, feelings and intentions. For Android, iPhone and Mac.",
        eyebrow="Astrology · Tarot · Destiny Matrix",
        lead="Natal chart, tarot readings and a journal for dreams, feelings and intentions.",
        intro=[
            "Small Omens brings astrology, tarot and the Destiny Matrix together in one calm, private place.",
            "In Spanish it is called Albedrío, and in Portuguese, Bom Presságio.",
        ],
        chips=["Coming soon to the App Store and Google Play", "Android · iPhone · Mac"],
        shots=["Natal chart", "Tarot reading", "Journal"],
        features_title="What's inside",
        features=[
            ("Your natal chart", ["Planets, houses, the ascendant and MC, aspects, the lunar nodes, Chiron and Lilith",
                                  "Today's sky and how it touches your chart", "Compatibility between two charts",
                                  "Several house systems and the sidereal zodiac"]),
            ("Tarot", ["The full 78-card Rider–Waite–Smith deck, shuffled and drawn by you",
                       "Six spreads, from the card of the day to the Celtic Cross",
                       "Log readings you do with your own deck"]),
            ("Destiny Matrix", ["Your matrix diagram from your birth date",
                                "The meaning of each position, after Natalia Ladini's method"]),
            ("Journal", ["Every reading is saved, with your notes", "Write down dreams, feelings and intentions",
                         "See which cards and feelings come up most"]),
            ("Library", ["A page for every card, with upright and reversed meanings",
                         "Golden Dawn correspondences"]),
            ("Private by design", ["Works without an account; your charts and readings stay on your phone",
                                   "Sign in with Google or Apple only to sync", "No ads"]),
        ],
        plans_title="Free and Premium",
        free=("Free", "Your full natal chart, today's sky, one three-card reading a day, the 22 major arcana and part of the matrix."),
        premium=("Premium", "Every spread, unlimited readings, the journal, personal transits, compatibility, the full matrix, the minor arcana and sync across your phone, tablet and computer."),
        price_note="Monthly, or yearly with a 7-day free trial. Cancel any time from your App Store or Google Play account.",
        quote="Small Omens is for reflection and entertainment. It does not predict the future and is not advice on health, money or law.",
        privacy="Privacy Policy", terms="Terms of Use", delete="Delete account",
        languages="Available in English, Spanish and Brazilian Portuguese.",
        lang_label="Language",
    ),
    "pt": dict(
        name="Bom Presságio",
        title="Bom Presságio · Small Omens",
        description="Seu mapa astral, leituras de tarô e um diário de sonhos, emoções e intenções. Para Android, iPhone e Mac.",
        eyebrow="Astrologia · Tarô · Matriz do Destino",
        lead="Seu mapa astral, leituras de tarô e um diário de sonhos, emoções e intenções.",
        intro=[
            "Bom Presságio reúne astrologia, tarô e a Matriz do Destino em um só lugar, tranquilo e privado.",
            "Em inglês ele se chama Small Omens e, em espanhol, Albedrío.",
        ],
        chips=["Em breve na App Store e no Google Play", "Android · iPhone · Mac"],
        shots=["Mapa natal", "Leitura de tarô", "Diário"],
        features_title="O que tem dentro",
        features=[
            ("Seu mapa astral", ["Planetas, casas, ascendente e meio do céu, aspectos, nodos lunares, Quíron e Lilith",
                                 "O céu de hoje e como ele toca o seu mapa", "Compatibilidade entre dois mapas",
                                 "Vários sistemas de casas e o zodíaco sideral"]),
            ("Tarô", ["O baralho Rider–Waite–Smith completo, 78 cartas que você embaralha e escolhe",
                      "Seis tiragens, da carta do dia à Cruz Celta",
                      "Registre as leituras que você faz com o seu próprio baralho"]),
            ("Matriz do Destino", ["O diagrama da sua matriz a partir da data de nascimento",
                                   "O significado de cada posição, pelo método de Natalia Ladini"]),
            ("Diário", ["Cada leitura fica salva, com as suas anotações", "Anote sonhos, emoções e intenções",
                        "Veja quais cartas e emoções aparecem mais"]),
            ("Biblioteca", ["Uma página para cada carta, com o significado normal e invertido",
                            "Correspondências da Golden Dawn"]),
            ("Privado desde o início", ["Funciona sem conta; seus mapas e leituras ficam no seu celular",
                                        "Entre com Google ou Apple só para sincronizar", "Sem anúncios"]),
        ],
        plans_title="Grátis e Premium",
        free=("Grátis", "Seu mapa natal completo, o céu de hoje, uma leitura de três cartas por dia, os 22 arcanos maiores e parte da matriz."),
        premium=("Premium", "Todas as tiragens, leituras ilimitadas, o diário, os trânsitos pessoais, a compatibilidade, a matriz completa, os arcanos menores e a sincronização entre celular, tablet e computador."),
        price_note="Mensal, ou anual com 7 dias de teste grátis. Cancele quando quiser na sua conta da App Store ou do Google Play.",
        quote="Bom Presságio é para reflexão e entretenimento. Não prevê o futuro e não é aconselhamento de saúde, dinheiro ou leis.",
        privacy="Política de privacidade", terms="Termos de uso", delete="Excluir conta",
        languages="Disponível em português do Brasil, espanhol e inglês.",
        lang_label="Idioma",
    ),
}

SHOTS = ["1-chart", "3-tarot", "5-journal"]


def page(lang: str, path: str) -> str:
    p = PAGES[lang]
    e = escape
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE}{href}">' for code, href, _ in LANGS
    )
    switch = "".join(
        f'<a href="{href}" hreflang="{code}" lang="{code}"' + (' aria-current="page"' if code == lang else "") + f">{label}</a>"
        for code, href, label in LANGS
    )
    intro = "".join(f"<p>{e(t)}</p>" for t in p["intro"])
    chips = "".join(f'<span class="chip{" dark" if i == 0 else ""}">{e(c)}</span>' for i, c in enumerate(p["chips"]))
    phones = "".join(
        f'<div class="phone"><img src="/img/{lang}-{s}.jpg" width="600" height="1304" alt="{e(alt)}" loading="eager"></div>'
        for s, alt in zip(SHOTS, p["shots"])
    )
    cards = "".join(
        f'<div class="card"><h3>{e(title)}</h3><ul>' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul></div>"
        for title, items in p["features"]
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["description"])}">
<meta name="theme-color" content="#F7F4ED" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0D14" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{path}">
{alternates}
<link rel="icon" type="image/png" href="/img/logo-light.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["description"])}">
<meta property="og:image" content="{SITE}/img/{lang}-1-chart.jpg">
<link rel="preload" href="/fonts/cormorant_garamond_medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
</head>
<body>
<div class="wrap">
  <header class="bar">
    <a class="brand" href="{path}">
      <picture>
        <source srcset="/img/logo-dark.png" media="(prefers-color-scheme: dark)">
        <img src="/img/logo-light.png" width="44" height="44" alt="">
      </picture>
      <span>{e(p["name"])}</span>
    </a>
    <nav class="langs" aria-label="{e(p["lang_label"])}">{switch}</nav>
  </header>

  <main>
    <div class="hero">
      <div>
        <p class="eyebrow">{e(p["eyebrow"])}</p>
        <h1>{e(p["name"])}</h1>
        <p class="lead">{e(p["lead"])}</p>
        {intro}
        <div class="chips">{chips}</div>
      </div>
      <div class="phones">{phones}</div>
    </div>

    <section>
      <h2>{e(p["features_title"])}</h2>
      <div class="grid">{cards}</div>
    </section>

    <section>
      <h2>{e(p["plans_title"])}</h2>
      <div class="plans">
        <div class="plan"><p class="eyebrow">{e(p["free"][0])}</p><p>{e(p["free"][1])}</p></div>
        <div class="plan premium"><p class="eyebrow">{e(p["premium"][0])}</p><p>{e(p["premium"][1])}</p></div>
      </div>
      <p class="note">{e(p["price_note"])}</p>
    </section>

    <blockquote>{e(p["quote"])}</blockquote>
  </main>

  <footer>
    <div class="links">
      <a href="{LEGAL}/privacy.html">{e(p["privacy"])}</a>
      <a href="{LEGAL}/terms.html">{e(p["terms"])}</a>
      <a href="{LEGAL}/delete-account.html">{e(p["delete"])}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <p>{e(p["languages"])}</p>
    <p>Small Omens · Albedrío · Bom Presságio</p>
  </footer>
</div>
</body>
</html>
"""


def legal_page(name: str) -> str:
    src = (ROOT / "legal" / f"{name}.html").read_text(encoding="utf-8")
    title = re.match(r"<!-- title: (.*?) -->", src).group(1)
    body = src.split("\n", 1)[1]
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="theme-color" content="#F7F4ED" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0D14" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}/{name}.html">
<link rel="icon" type="image/png" href="/img/logo-light.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<div class="wrap">
  <header class="bar">
    <a class="brand" href="/">
      <picture>
        <source srcset="/img/logo-dark.png" media="(prefers-color-scheme: dark)">
        <img src="/img/logo-light.png" width="44" height="44" alt="">
      </picture>
      <span>Small Omens · Albedrío</span>
    </a>
    <nav class="langs" aria-label="Legal">
      <a href="/privacy.html"{' aria-current="page"' if name == "privacy" else ""}>Privacidad / Privacy</a>
      <a href="/terms.html"{' aria-current="page"' if name == "terms" else ""}>Términos / Terms</a>
    </nav>
  </header>
  <main class="doc">
{body}
  </main>
  <footer>
    <div class="links">
      <a href="/">Small Omens</a> <a href="/es/">Albedrío</a> <a href="/pt/">Bom Presságio</a>
      <a href="/delete-account.html">Eliminar cuenta / Delete account</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
  </footer>
</div>
</body>
</html>
"""


for name in ("privacy", "terms", "delete-account"):
    (ROOT / f"{name}.html").write_text(legal_page(name), encoding="utf-8")
    print("wrote", f"{name}.html")

for code, href, _ in LANGS:
    out = ROOT / href.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(code, href), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))

# The English page used to be /en/ (Spanish was the root while the site was albedrioapp.com): keep old links working.
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en" / "index.html").write_text(
    f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Small Omens</title>
<link rel="canonical" href="{SITE}/">
<meta http-equiv="refresh" content="0; url=/">
</head>
<body><p><a href="/">Small Omens</a></p></body>
</html>
""",
    encoding="utf-8",
)
print("wrote en/index.html (redirect to /)")
