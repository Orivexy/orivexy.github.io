"""Builds the animated cover (cover.gif) from the frames that _src/portada_gif.js leaves in output/portada_gif/.

    python orivexy.github.io/_src/portada_gif.py

One palette for every frame (no flicker between frames), no dithering (flat colours and text stay clean), and the
frames that do not change are merged into one longer frame, so the file stays small.
"""
from pathlib import Path

from PIL import Image, ImageChops

ECOMERCE = Path(__file__).resolve().parents[2]
ORIGEN = ECOMERCE / "output" / "portada_gif"
DESTINOS = [ECOMERCE / "orivexy-pagos-wt" / "odoo" / "orivexy_payments" / "static" / "description" / "cover.gif",
            ECOMERCE / "orivexy.github.io" / "img" / "cover.gif"]
FPS = 20

marcos = [Image.open(p).convert("RGB") for p in sorted(ORIGEN.glob("f*.png"))]
if len(marcos) < 2:
    raise SystemExit(f"No frames in {ORIGEN}: run _src/portada_gif.js first")
# The palette of the whole animation: a sample of every few frames side by side.
# Every 6th frame, so the half-faded colours of the transitions are in it too.
elegidos = marcos[::6]
muestra = Image.new("RGB", (marcos[0].width, marcos[0].height * len(elegidos)))
for n, m in enumerate(elegidos):
    muestra.paste(m, (0, n * marcos[0].height))
paleta = muestra.quantize(colors=255, method=Image.Quantize.MEDIANCUT)

unidos, duraciones = [], []
for m in marcos:
    q = m.quantize(palette=paleta, dither=Image.Dither.NONE)
    if unidos and not ImageChops.difference(q.convert("RGB"), unidos[-1].convert("RGB")).getbbox():
        duraciones[-1] += 1000 // FPS
        continue
    unidos.append(q)
    duraciones.append(1000 // FPS)

for destino in DESTINOS:
    destino.parent.mkdir(parents=True, exist_ok=True)
    unidos[0].save(destino, save_all=True, append_images=unidos[1:], duration=duraciones, loop=0,
                   optimize=True, disposal=1)
    print(f"{destino}  {destino.stat().st_size / 1024:.0f} KB  {len(unidos)} frames ({len(marcos)} rendered)")
