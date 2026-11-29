# Recorta da arte do painel as peças do fundo do site de sorteio.
# Laterais: tela inteira (0-768) com a zona morta (y<256) transparente, menos a coluna de mármore.
from PIL import Image, ImageFilter
import numpy as np, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(HERE, "..", "assets")
art = Image.open(os.path.join(ROOT, "PAINEL LED FUNDO.png")).convert("RGB").resize((3324, 768), Image.LANCZOS)
plate = Image.open(os.path.join(ROOT, "_loop", "bg_plate.png")).convert("RGB")

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def wing(x0, x1, col_side):
    im = art.crop((x0, 0, x1, 768)); a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    lum = a @ np.array([.299, .587, .114], np.float32)
    silk = smooth(yy, 256, 420)
    band = (xx < 128) if col_side == "left" else (xx > W - 128)
    grey = 1 - smooth(a[..., 2] - a[..., 0], 14, 30)   # mármore é cinza; a seda é azul
    col = (smooth(lum, 48, 80) * grey * band * (yy > 150)).astype(np.float32)
    m = Image.fromarray((col * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
    col = np.asarray(m).astype(np.float32) / 255
    alpha = np.maximum(silk, col)
    rgba = np.dstack([a, alpha * 255]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")

wing(0, 1024, "left").save(os.path.join(OUT, "lado_esq.webp"), quality=90)
wing(2304, 3324, "right").save(os.path.join(OUT, "lado_dir.webp"), quality=90)
plate.crop((1024, 0, 2304, 300)).save(os.path.join(OUT, "seda_topo.webp"), quality=90)
print("ok")
