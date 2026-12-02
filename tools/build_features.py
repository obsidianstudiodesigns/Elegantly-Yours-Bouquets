"""Single feature photos (the client's own) used outside the galleries:
the intro photo, the How it works photo, the Why photo and the lace texture tile."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_source" / "bouquets"
IMG = ROOT / "assets" / "img"

LACE = "Lace only with rhinestone and accessories"
BOTH = "Flowers and Lace"


def f(stamp):
    return f"WhatsApp Image 2026-11-30 at {stamp}.jpeg"


FEATURES = {
    # name: (folder, file, crop fractions or None, widths)
    "feature-lace-ball": (LACE, f("11.05.55 (2)"), None, (900, 560)),
    "feature-lilac": (BOTH, f("11.26.03"), None, (1000, 640)),
    # stand-in until the client's bride photo (pink bouquet, lace collar, pearl drape) arrives
    "feature-bride": (BOTH, f("11.26.02 (1)"), None, (900, 600)),
    # the rose-lace cloth from her own photo, used as a texture
    "texture-lace": (LACE, f("11.05.55 (2)"), (0, 0, 1, .22), (1000, 600)),
}

for name, (folder, file, crop, widths) in FEATURES.items():
    im = ImageOps.exif_transpose(Image.open(SRC / folder / file)).convert("RGB")
    if crop:
        l, t, r, b = crop
        im = im.crop((int(im.width * l), int(im.height * t), int(im.width * r), int(im.height * b)))
    for label, w in zip(("lg", "sm"), widths):
        w = min(w, im.width)
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(IMG / f"{name}-{label}.webp", "WEBP", quality=80, method=6)
        print(f"{name}-{label}.webp", (w, h))
