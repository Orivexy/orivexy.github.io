"""Crops the Odoo screenshots in img/raw (fictitious data, 2x) into the WebP pictures of the page (img/v2).
Run: python _src/capturas.py  (img/raw is not published: see .gitignore)."""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "img" / "raw", ROOT / "img" / "v2"
OUT.mkdir(parents=True, exist_ok=True)

# name: (source, crop box in 1x CSS pixels or None for the whole picture, output width)
CORTES = {
    "tablero": ("tablero", (0, 60, 1440, 900), 1600),
    "validador": ("ticket_incidencia_pantalla", (0, 60, 1440, 800), 1600),
    "firma-pendiente": ("ticket_firmas_cabecera", (0, 60, 1440, 520), 1600),
    "autorizado": ("ticket_autorizado", (0, 60, 1440, 520), 1600),
    "certificados": ("certificados", (0, 60, 1440, 480), 1600),
    "actividad": ("actividad", (0, 60, 1440, 560), 1600),
    "panel": ("panel", (90, 40, 1350, 520), 1400),
    "visor": ("visor_certificado", (30, 170, 980, 880), 1100),
    "subir": ("subir_certificado", None, 1100),
    "semaforo": ("semaforo_incidencia", None, 1400),
    "tarjeta": ("tarjeta_incidencia", None, 1400),
    "tarjeta-ok": ("tarjeta_correcta", None, 1400),
    "tarjeta-captura": ("tarjeta_captura", None, 1400),
    "firmas": ("firmas_dos", None, 1400),
}

for idioma, prefijo in (("es", ""), ("en", "en_")):
    for nombre, (fuente, caja, ancho) in CORTES.items():
        ruta = RAW / f"{prefijo}{fuente}.png"
        if not ruta.exists():
            ruta = RAW / f"{fuente}.png"  # no English shot of this one: the Spanish one
        im = Image.open(ruta).convert("RGB")
        if caja:
            im = im.crop(tuple(v * 2 for v in caja))
        if im.width > ancho:
            im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
        destino = OUT / f"{idioma}-{nombre}.webp"
        im.save(destino, "WEBP", quality=82, method=6)
        print(destino.name, im.size, destino.stat().st_size // 1024, "KB")
