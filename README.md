# ORIVEXY Verify — website

Source of **[orivexy.github.io](https://orivexy.github.io/)**, the website of ORIVEXY Verify, an Odoo module that
checks every supplier payment against the bank's ownership certificate before two different people sign it.

![ORIVEXY Verify: the validator inside a payment ticket](img/v2/en-validador.webp)

| | |
|---|---|
| Buy the module | [Odoo Apps · €449.99 one-time](https://apps.odoo.com/apps/modules/18.0/orivexy_payments) (Odoo 16 to 20) |
| Website | [English](https://orivexy.github.io/) · [Español](https://orivexy.github.io/es/) · [Català](https://orivexy.github.io/ca/) |
| Installation | [Step-by-step guide](https://orivexy.github.io/odoo-sh/en/) · [En español](https://orivexy.github.io/odoo-sh/) |
| Legal | [Privacy](https://orivexy.github.io/privacy.html) · [Terms](https://orivexy.github.io/terms.html) |

This repository holds only the website. The module itself is sold on Odoo Apps and is not distributed here.

## How the site is built

- `_src/textos.py` — every text, in English, Spanish and Catalan.
- `_src/build.py` — writes the three home pages from those texts, the installation guide (`_src/guia.py`), `404.html` and `sitemap.xml`.
- `_src/capturas.py` — crops the real module screenshots into `img/v2/`.
- `_src/video_web.js`, `_src/og.html` — the product video of each language (`img/v2/*-promo.mp4`) and the sharing pictures.
- `assets/web.css`, `assets/web.js` — styles and the three live parts (document switch, four steps, email check).

```bash
python _src/build.py
```

Every company, person and IBAN shown is fictitious (bank code 7031, which does not exist).

Contact: ericmunizgeneb@gmail.com
