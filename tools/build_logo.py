"""Lift the Elegantly Yours logo off its white Facebook background.

Writes into _source/logo/:
  logo-full.png      whole lock-up, transparent
  logo-bouquet.png   the watercolour bouquet + arc only (favicon / mark)
  logo-script.png    the "Elegantly Yours" script only (header wordmark)
"""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_source" / "fb" / "logo.jpg"
OUT = ROOT / "_source" / "logo"
OUT.mkdir(parents=True, exist_ok=True)


def color_to_alpha(img):
    """GIMP-style white-to-alpha: keeps watercolour edges soft."""
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255.0
    alpha = np.max(1.0 - a, axis=2)
    alpha = np.clip((alpha - 0.012) / 0.988, 0, 1)  # kill jpeg noise in the white
    safe = np.where(alpha > 1e-4, alpha, 1)[..., None]
    rgb = (a - (1.0 - alpha[..., None])) / safe
    rgb = np.clip(rgb, 0, 1)
    out = np.dstack([rgb, alpha]) * 255
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def trim(im, pad=6):
    bbox = im.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def main():
    full = color_to_alpha(Image.open(SRC))
    trim(full).save(OUT / "logo-full.png")
    import sys
    by = int(sys.argv[1]) if len(sys.argv) > 1 else 560
    trim(full.crop((0, 0, full.width, by))).save(OUT / "logo-bouquet.png")
    trim(full.crop((0, by, full.width, 960))).save(OUT / "logo-script.png")
    print("ok", by)


if __name__ == "__main__":
    main()
