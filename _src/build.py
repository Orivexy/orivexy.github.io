"""Builds index.html (English), es/index.html and ca/index.html from textos.py.
Run: python _src/build.py   (pictures: python _src/capturas.py)

Direction «Colour chapters» (tasteskill, seed 387916166): every section is a flat field; the chapters take the colours
of the validator's own results (match, no match, no certificate, manual review)."""
import hashlib
import html
import json
import subprocess
import sys
from datetime import date
from urllib.parse import quote
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import guia  # noqa: E402
from textos import APPS, IB, LANGS, LINKS, MAIL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://orivexy.github.io/"
VER = hashlib.sha1((ROOT / "assets" / "web.css").read_bytes() + (ROOT / "assets" / "web.js").read_bytes()).hexdigest()[:8]
SIZES = {  # width, height of the WebP pictures (img/v2), the same in both languages
    "tablero": (1600, 933), "validador": (1600, 822), "firma-pendiente": (1600, 511), "autorizado": (1600, 511),
    "certificados": (1600, 467), "actividad": (1600, 556), "panel": (1400, 533), "visor": (1100, 822),
    "subir": (1100, 296), "semaforo": (1400, 127), "tarjeta": (1400, 436), "firmas": (1400, 573),
}
BOARD_SPANS = {"tarjeta": 6, "firmas": 6, "tablero": 7, "visor": 5, "certificados": 6, "actividad": 6}  # of 12 columns
BOARD_FIELDS = ["amber", "light", "navy", "deep", "light", "navy"]


def mod97_ok(iban):
    s = iban.replace(" ", "")
    n = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(n) % 97 == 1


for _k, _v in IB.items():  # the fictitious accounts are valid IBANs (and impossible accounts: bank 7031)
    assert mod97_ok(_v) and _v.replace(" ", "")[4:8] == "7031", _k


def e(s):
    return html.escape(s, quote=True)


def pic(L, name, alt, cls="", lazy=True):
    w, h = SIZES[name]
    src = f'{L["base"]}img/v2/{L["img"]}-{name}'
    return (f'<img class="{cls}" src="{src}.webp" srcset="{src}-800.webp 800w, {src}.webp {w}w" '
            f'sizes="(max-width: 900px) 100vw, 60vw" width="{w}" height="{h}" alt="{e(alt)}"'
            f'{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}>')


def page(L):
    b = L["base"]
    apps = APPS.format(v="18.0")
    url = SITE + L["path"]
    demo = f"mailto:{MAIL}?subject={quote(L['demo_subject'])}"

    def href(h):
        return {"APPS": apps, "DEMO": demo, **LINKS}.get(h) or b + h
    langs = [("es", "ES", "es/"), ("ca", "CA", "ca/"), ("en", "EN", "")]
    lang_links = "".join(
        f'<a href="{b}{p or "./"}" lang="{c}" hreflang="{c}"{" aria-current=\"page\"" if c == L["lang"] else ""}>{t}</a>'
        for c, t, p in langs)
    alternates = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">\n' for c, _t, p in langs)
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ORIVEXY Verify",
          "applicationCategory": "BusinessApplication",
          "operatingSystem": "Odoo 16–20 (Odoo.sh, Community, Enterprise)", "description": L["desc"],
          "inLanguage": L["lang"], "url": url, "image": SITE + f"img/v2/{L['img']}-validador.webp",
          "author": {"@type": "Person", "name": "Eric Muñiz Genebriera"},
          "offers": {"@type": "Offer", "price": "449.99", "priceCurrency": "EUR", "url": apps,
                     "availability": "https://schema.org/InStock"}}

    # ---------------------------------------------------------------- hero (waterline)
    lines = " ".join(f'<span class="water__line"><span class="water__in">{e(x)}</span></span>' for x in L["hero"])
    hero = f"""<section class="hero" aria-labelledby="t">
  <div class="water water--top"><h1 class="water__h" id="t">{lines}</h1></div>
  <div class="water water--low" aria-hidden="true"><p class="water__h">{lines}</p></div>
  <div class="hero__low">
    <div class="hero__sub"><p class="hero__key">{e(L['hero_key'])}</p><p>{e(L['hero_sub'])}</p>
      <p class="acts"><a class="button" href="{apps}">{e(L['action'])}</a><a class="button button--line" href="{demo}">{e(L['demo'])}</a></p></div>
    <figure class="hero__shot"><video class="hero__video" src="{b}img/v2/{L['img']}-validador.webm" poster="{b}img/v2/{L['img']}-validador.webp"
      width="1280" height="800" autoplay muted loop playsinline preload="metadata" aria-label="{e(L['hero_alt'])}"></video></figure>
  </div>
</section>"""

    # ---------------------------------------------------------------- 1 · one control, blown up
    first = L["ctl"][0]
    options = "".join(
        f'<label class="seg__opt"><input type="radio" name="doc" value="{k}"{" checked" if i == 0 else ""}>'
        f'<span>{e(lbl)}</span></label>'
        for i, (k, lbl, _h, _v, _p) in enumerate(L["ctl"]))
    control = f"""<section class="ch ch--verdict" data-verdict="{first[0]}" aria-labelledby="ctl-t">
  <div class="verdict__text">
    <h2 class="h-sec" id="ctl-t" data-ctl-head aria-live="polite">{e(first[2])}</h2>
    <p class="lead" data-ctl-p>{e(first[4])}</p>
  </div>
  <div class="verdict__ctl" data-ui>
    <fieldset class="seg">
      <legend>{e(L['ctl_label'])}</legend>
      <div class="seg__opts">{options}</div>
    </fieldset>
    <p class="seg__value"><span class="seg__dot" aria-hidden="true"></span><span data-ctl-value>{e(first[3])}</span></p>
  </div>
</section>"""

    # ---------------------------------------------------------------- 2 · drag through the stages
    stage_pics = "".join(
        f'<figure class="stage__pic{" is-on" if i == 0 else ""}" data-stage-pic="{i}">'
        f'{pic(L, img, alt, lazy=i > 0)}</figure>'
        for i, (_n, _c, _p, img, alt) in enumerate(L["how"]))
    stage_names = "".join(f'<li{" class=\"is-on\"" if i == 0 else ""}>{e(n)}</li>' for i, (n, *_r) in enumerate(L["how"]))
    how = f"""<section class="ch ch--how" aria-labelledby="how-t">
  <div class="how__left">
    <h2 class="h-sec" id="how-t" data-how-clause aria-live="polite">{e(L['how'][0][1])}</h2>
    <p class="body" data-how-p>{e(L['how'][0][2])}</p>
  </div>
  <div class="how__right" data-ui>{stage_pics}</div>
  <div class="how__rail">
    <label class="sr-only" for="how-range">{e(L['how_label'])}</label>
    <input id="how-range" type="range" min="0" max="3" step="1" value="0" data-how-range
           aria-valuetext="{e(L['how'][0][0])}">
    <ol class="how__names" aria-hidden="true">{stage_names}</ol>
  </div>
</section>"""

    # ---------------------------------------------------------------- 3 · close-ups on a board
    tiles = []
    for i, (img, name, line) in enumerate(L["board"]):
        full = f'{b}img/v2/{L["img"]}-{img}.webp'
        tiles.append(f"""<figure class="tile tile--{BOARD_FIELDS[i]}" style="--c:{BOARD_SPANS[img]}" data-reveal>
      <figcaption><strong>{e(name)}</strong><span>{e(line)}</span></figcaption>
      <a class="tile__pic" data-ui href="{full}">{pic(L, img, name)}</a>
    </figure>""")
    board = f"""<section class="board" aria-labelledby="board-t">
  <h2 class="h-sec board__h" id="board-t">{e(L['board_title'])}</h2>
  {''.join(tiles)}
</section>"""

    # ---------------------------------------------------------------- 4 · input half, output half
    C = L["io_card"]
    io_ok = L["io_js"]["mismatch"]
    email = L["io_email"].format(doc=IB["doc"])
    io = f"""<section class="ch ch--io" aria-labelledby="io-t" data-io>
  <div class="io__in">
    <label class="io__label" for="io-email">{e(L['io_label'])}</label>
    <textarea id="io-email" class="io__email" rows="11" spellcheck="false" data-io-email>{e(email)}</textarea>
  </div>
  <div class="io__out">
    <div class="vcard vcard--mismatch" data-ui data-io-card aria-live="polite">
      <div class="vcard__top">
        <span class="vcard__icon" aria-hidden="true"></span>
        <div><p class="vcard__plain" data-io-plain>{e(io_ok[0])}</p><p class="vcard__src">invoice_T-0981.pdf</p></div>
        <span class="vcard__badge" data-io-badge>{e(io_ok[1])}</span>
      </div>
      <div class="vcard__compare">
        <div class="vcard__side"><p class="vcard__lbl">{e(C['doc'])}</p><p class="vcard__iban" data-io-doc>{IB['doc']}</p><p class="vcard__src">{e(C['holder'])}</p></div>
        <div class="vcard__side vcard__side--cert"><p class="vcard__lbl">{e(C['cert'])}</p><p class="vcard__iban">{IB['cert']}</p><p class="vcard__src">{e(C['holder'])}</p></div>
      </div>
      <p class="vcard__note" data-io-note>{e(io_ok[2])}</p>
      <p class="vcard__src">{e(C['file'])}</p>
    </div>
  </div>
  <h2 class="io__head" id="io-t"><span>{e(L['io_head'][0])}</span> <span>{e(L['io_head'][1])}</span></h2>
</section>"""

    # ---------------------------------------------------------------- 4b · the bank's own check and the module
    vh = L["vs_head"]
    rows = "".join(f'<tr><th scope="row">{e(k)}</th><td data-h="{e(vh[1])}">{e(x)}</td><td data-h="{e(vh[2])}">{e(y)}</td></tr>'
                   for k, x, y in L["vs"])
    versus = f"""<section class="ch--vs" aria-labelledby="vs-t">
  <div class="vs__top"><h2 class="h-sec" id="vs-t">{e(L['vs_title'])}</h2><p class="lead">{e(L['vs_p'])}</p></div>
  <table class="vs"><thead><tr><td></td><th scope="col">{e(vh[1])}</th><th scope="col">{e(vh[2])}</th></tr></thead><tbody>{rows}</tbody></table>
</section>"""

    # ---------------------------------------------------------------- 5 · the ticket
    lines_p = "".join(f"<li>{e(x)}</li>" for x in L["price_lines"])
    price_notes = "".join(f'<li><strong>{e(t)}</strong><span>{e(x)}</span><a href="{href(h)}">{e(a)}</a></li>'
                          for t, x, h, a in L["price_notes"])
    price = f"""<section class="ch ch--price" aria-labelledby="price-t">
  <div class="ticket">
    <div class="ticket__main">
      <h2 class="h-sec" id="price-t">{e(L['price_title'])}</h2>
      <ul class="ticket__lines">{lines_p}</ul>
    </div>
    <div class="ticket__stub">
      <p class="ticket__num">{e(L['price_num'])}</p>
      <p class="ticket__per">{e(L['price_per'])}</p>
      <a class="button button--bar" href="{apps}">{e(L['action'])}</a>
    </div>
    <span class="ticket__notch ticket__notch--a" aria-hidden="true"></span>
    <span class="ticket__notch ticket__notch--b" aria-hidden="true"></span>
  </div>
  <ul class="price__notes">{price_notes}</ul>
  <video class="price__video" src="{b}img/v2/{L['lang']}-promo.mp4" poster="{b}img/v2/{L['lang']}-promo.webp" width="1280" height="720"
    muted loop playsinline controls preload="none" data-autoplay aria-label="{e(L['video_alt'])}"></video>
</section>"""

    # ---------------------------------------------------------------- 6 · questions
    faq_items = "".join(
        f'<details name="faq"{" open" if i == 0 else ""}><summary>{e(q)}<span class="plus" aria-hidden="true"></span></summary>'
        f'<p>{e(a)}</p></details>' for i, (q, a) in enumerate(L["faq"]))
    faq = f"""<section class="ch ch--faq" aria-labelledby="faq-t">
  <div class="faq__side">
    <h2 class="h-sec" id="faq-t">{e(L['faq_title'])}</h2>
    <div class="who"><img src="{b}img/v2/eric.webp" width="240" height="240" loading="lazy" decoding="async" alt="{e(L['who_alt'])}">
      <h3>{e(L['who_title'])}</h3><p>{e(L['who'])}</p>
      <p class="who__links"><a href="{LINKS['LINKEDIN']}">LinkedIn</a><a href="{demo}">{e(L['demo'])}</a></p></div>
  </div>
  <div class="faq__list">{faq_items}</div>
</section>"""

    # ---------------------------------------------------------------- 7 · first step, already open
    D = L["dlg"]
    kinds = "".join(
        f'<label class="dseg__opt"><input type="radio" name="kind" value="{i}"{" checked" if i == 1 else ""}><span>{e(k)}</span></label>'
        for i, k in enumerate(D["kinds"]))
    cta = f"""<section class="ch ch--cta" aria-labelledby="cta-t">
  <div class="cta__text">
    <h2 class="h-sec" id="cta-t"><span>{e(L['cta_title'][0])}</span> <span>{e(L['cta_title'][1])}</span></h2>
    <p class="body">{e(L['cta_p'])}</p>
    <p><a class="button button--ink" href="{demo}">{e(L['demo'])}</a></p>
  </div>
  <div class="dlg" data-ui role="group" aria-labelledby="dlg-t">
    <p class="dlg__title" id="dlg-t">{e(D['title'])}</p>
    <div class="dlg__body">
      <div class="dlg__row"><span class="dlg__lbl">{e(D['company'])}</span><span class="dlg__val">{e(D['company_v'])}</span></div>
      <div class="dlg__row"><label class="dlg__lbl" for="dlg-contact">{e(D['contact'])}</label><input id="dlg-contact" class="dlg__input" value="{e(D['contact_v'])}" autocomplete="off"></div>
      <div class="dlg__row"><span class="dlg__lbl" id="dlg-kind">{e(D['contact'])}</span><div class="dseg" role="radiogroup" aria-labelledby="dlg-kind">{kinds}</div></div>
      <div class="dlg__row"><span class="dlg__lbl">{e(D['file'])}</span><span class="dlg__file">{e(D['file_v'])}</span></div>
    </div>
    <div class="dlg__foot"><a class="button" href="{apps}">{e(D['go'])}</a></div>
  </div>
</section>"""

    # ---------------------------------------------------------------- footer: contact as the headline
    links = "".join(f'<a href="{href(h)}">{e(t)}</a>' for h, t in L["foot_links"])
    notes = "".join(f"<p>{e(n)}</p>" for n in L["foot_notes"])
    user, dom = MAIL.split("@")
    foot = f"""<footer class="foot" aria-label="ORIVEXY Verify">
  <div class="foot__top"><div class="foot__notes">{notes}</div><a class="foot__up" href="#t">{e(L['foot_top'])}</a></div>
  <a class="foot__mail" href="mailto:{MAIL}" aria-label="{e(L['mail_label'])}: {MAIL}"><span>{user}</span><span>@{dom}</span></a>
  <nav class="foot__links" aria-label="{e(L['mail_label'])}">{links}</nav>
  <div class="foot__meta"><p>© 2026 ORIVEXY</p><p>{e(L['foot_year'])}</p></div>
</footer>"""

    i18n = {"ctl": {k: [h, v, p] for k, _l, h, v, p in L["ctl"]}, "how": [[n, c, p] for n, c, p, _i, _a in L["how"]],
            "io": L["io_js"], "cert": IB["cert"].replace(" ", "")}

    return f"""<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(L['title'])}</title>
<meta name="description" content="{e(L['desc'])}">
<link rel="canonical" href="{url}">
{alternates}<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ORIVEXY Verify">
<meta property="og:locale" content="{L['og_locale']}">
<meta property="og:title" content="{e(L['title'])}">
<meta property="og:description" content="{e(L['desc'])}">
<meta property="og:image" content="{SITE}img/v2/og-{L['lang']}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2747">
<link rel="icon" href="{b}img/web-simbolo.svg" type="image/svg+xml">
<link rel="preload" href="{b}assets/fonts/stack-sans-text-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}assets/fonts/stack-sans-headline-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}assets/web.css?v={VER}">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="bar">
  <a class="bar__brand" href="{b or './'}"><img src="{b}img/web-simbolo.svg" width="28" height="28" alt="">ORIVEXY<span class="bar__v"> Verify</span></a>
  <nav class="bar__nav" aria-label="ORIVEXY Verify"><span class="bar__langs">{lang_links}</span><a class="button button--small" href="{apps}"><span class="wide">{e(L['action'])}</span><span class="narrow">{e(L['action_short'])}</span></a></nav>
</header>
<main>
{hero}
{control}
{how}
{board}
{io}
{versus}
{price}
{faq}
{cta}
</main>
{foot}
<script type="application/json" id="i18n">{json.dumps(i18n, ensure_ascii=False)}</script>
<script src="{b}assets/web.js?v={VER}" defer></script>
</body>
</html>
"""


def not_found():
    """404.html: absolute addresses, because GitHub Pages serves it at any path."""
    css = f"/assets/web.css?v={VER}"
    rows = "".join(f'<p lang="{c}"><strong>{t}</strong><br><a href="/{p}">{a}</a></p>' for c, t, p, a in (
        ("en", "This page does not exist.", "", "Go to ORIVEXY Verify"),
        ("es", "Esta página no existe.", "es/", "Ir a ORIVEXY Verify"),
        ("ca", "Aquesta pàgina no existeix.", "ca/", "Anar a ORIVEXY Verify")))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · ORIVEXY Verify</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/img/web-simbolo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{css}">
<style>main{{max-width:640px;margin:0 auto;padding:18vh 24px 80px;font-size:20px;line-height:1.5}}main p{{margin:0 0 28px}}main a{{color:var(--deep)}}</style>
</head>
<body>
<main>
<h1 style="font-size:clamp(36px,6vw,64px);line-height:1.05;margin:0 0 40px">404</h1>
{rows}
</main>
</body>
</html>
"""


def sitemap():
    """Dates are those of the last commit of each page (today when it has changes)."""
    groups = [[("en", ""), ("es", "es/"), ("ca", "ca/")], [("es", "odoo-sh/"), ("en", "odoo-sh/en/")],
              [(None, "privacy.html")], [(None, "terms.html")]]
    out = []
    for group in groups:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{p}"/>' for c, p in group if c)
        for _c, p in group:
            f = p if p.endswith(".html") else p + "index.html"
            run = lambda *a: subprocess.run(["git", *a, "--", f], cwd=ROOT, capture_output=True, text=True).stdout.strip()
            day = date.today().isoformat() if run("status", "--porcelain") else run("log", "-1", "--format=%cs")
            out.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{day}</lastmod>{alts}</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(out) + "\n</urlset>\n")


def main():
    for L in LANGS:
        dest = ROOT / L["path"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page(L), encoding="utf-8", newline="\n")
        print("ok", dest.relative_to(ROOT))
    guia.build()
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8", newline="\n")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
