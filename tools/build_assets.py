"""Build every image the site ships from the raw files in _source/ (git-ignored).

Run build_logo.py and build_wordmark.py first.

- WebP photos at two widths (Facebook photos and generated scene-setters)
- the logo lock-up and the one-colour script wordmark
- favicons, touch and manifest icons
- the 1200x630 share image WhatsApp and Facebook show for links
- the Phosphor icon sprite pasted into the pages
"""
from pathlib import Path
import re

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_source"
IMG = ROOT / "assets" / "img"
IMG.mkdir(parents=True, exist_ok=True)

PEARL = (246, 243, 243)


def save_webp(im, name, quality=80):
    im.save(IMG / f"{name}.webp", "WEBP", quality=quality, method=6)
    print(f"{name}.webp", im.size)


def webp(src, name, widths, quality=80, grade=False, crop=None):
    im = Image.open(src).convert("RGB")
    if crop:
        l, t, r, b = crop
        im = im.crop((int(im.width * l), int(im.height * t), int(im.width * r), int(im.height * b)))
    if grade:
        # phone photos: lift shadows a touch and pull saturation down so they sit with the pearl palette
        im = ImageEnhance.Color(im).enhance(0.9)
        im = ImageEnhance.Brightness(im).enhance(1.04)
        im = ImageEnhance.Contrast(im).enhance(0.97)
    for label, w in zip(("lg", "sm"), widths):
        w = min(w, im.width)
        h = round(im.height * w / im.width)
        save_webp(im.resize((w, h), Image.LANCZOS), f"{name}-{label}", quality)


# photos ---------------------------------------------------------------------
gen = SRC / "gen"
webp(gen / "hero-wide.png", "hero-wide", [1536, 1024], quality=82)
webp(gen / "hero-tall.png", "hero-tall", [864, 560], quality=80)
webp(gen / "atelier.png", "atelier", [1280, 720])
webp(gen / "keepsake.png", "keepsake", [960, 600])

fb = SRC / "fb"
real = {
    "p6": ("lace-ball", None),
    "p7": ("blush-lilac", None),
    "p8": ("peach-posy", None),
    "p3": ("ivory-rose", (0, 0, 1, 0.82)),
    "p1": ("centre-tall-1", None),
    "p2": ("centre-tall-2", None),
    "p4": ("centre-mirror", None),
    # p5 is a logo banner, not a photo of work
}
for k, (v, crop) in real.items():
    webp(fb / f"{k}.jpg", v, [1000, 600], quality=80, grade=True, crop=crop)

# logo -----------------------------------------------------------------------
logo = Image.open(SRC / "logo" / "logo-full.png").convert("RGBA")
for w, label in ((720, "lg"), (420, "sm")):
    h = round(logo.height * w / logo.width)
    out = logo.resize((w, h), Image.LANCZOS)
    out.save(IMG / f"logo-{label}.webp", "WEBP", quality=88, method=6)
    out.save(IMG / f"logo-{label}.png", optimize=True)
    print("logo", label, out.size)

script = Image.open(SRC / "logo" / "script-mask.png").convert("RGBA")
w = 520
h = round(script.height * w / script.width)
script.resize((w, h), Image.LANCZOS).save(IMG / "wordmark.png", optimize=True)
print("wordmark", (w, h))

# icons ----------------------------------------------------------------------
bouquet = Image.open(SRC / "logo" / "logo-bouquet.png").convert("RGBA")
side = int(max(bouquet.size) * 1.12)


def icon(size, pad=0.06, round_bg=False):
    canvas = Image.new("RGBA", (side, side), PEARL + (255,))
    b = bouquet
    s = (1 - 2 * pad) * side / max(b.size)
    b = b.resize((int(b.width * s), int(b.height * s)), Image.LANCZOS)
    canvas.alpha_composite(b, ((side - b.width) // 2, (side - b.height) // 2))
    out = canvas.resize((size, size), Image.LANCZOS)
    if round_bg:
        mask = Image.new("L", (size * 4, size * 4), 0)
        from PIL import ImageDraw
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=size * 4 // 5, fill=255)
        out.putalpha(mask.resize((size, size), Image.LANCZOS))
    return out


# tight crop for tiny sizes: the rose heads only, so 16px still reads as roses
roses = bouquet.crop((int(bouquet.width * 0.18), int(bouquet.height * 0.08), int(bouquet.width * 0.82), int(bouquet.height * 0.78)))


def tiny(size):
    canvas = Image.new("RGBA", (roses.width, roses.width), PEARL + (255,))
    canvas.alpha_composite(roses, (0, (roses.width - roses.height) // 2))
    return canvas.resize((size, size), Image.LANCZOS)


for s in (16, 32, 48):
    tiny(s).save(ROOT / f"favicon-{s}.png")
tiny(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
icon(180).convert("RGB").save(ROOT / "apple-touch-icon.png")
icon(192).save(ROOT / "icon-192.png")
icon(512).save(ROOT / "icon-512.png")
icon(512, pad=0.18).save(ROOT / "icon-maskable-512.png")
print("icons done")

# share image ----------------------------------------------------------------
W, H = 1200, 630
bg = Image.open(gen / "hero-wide.png").convert("RGB")
s = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
x = bg.width - W
bg = bg.crop((x, (bg.height - H) // 2, x + W, (bg.height - H) // 2 + H)).convert("RGBA")
# pearl wash over the left so the lock-up reads cleanly
grad = np.zeros((H, W), np.float32)
xs = np.linspace(0, 1, W)
grad[:] = np.clip(1.08 - xs * 1.55, 0, 0.94)
wash = Image.new("RGBA", (W, H), PEARL + (0,))
wash.putalpha(Image.fromarray((grad * 255).astype(np.uint8)))
bg.alpha_composite(wash)
lh = 560
lw = round(logo.width * lh / logo.height)
lg = logo.resize((lw, lh), Image.LANCZOS)
bg.alpha_composite(lg, (64, (H - lh) // 2))
bg.convert("RGB").save(IMG / "og-share.jpg", quality=86, optimize=True, progressive=True)
print("og-share.jpg", (W, H))

# sprite ---------------------------------------------------------------------
parts = []
for svg in sorted((SRC / "icons").glob("*.svg")):
    body = svg.read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", body, re.S).group(1)
    inner = re.sub(r'<rect width="256" height="256" fill="none"/>', "", inner)
    parts.append(f'<symbol id="i-{svg.stem}" viewBox="0 0 256 256">{inner.strip()}</symbol>')
(SRC / "sprite.txt").write_text("\n".join(parts))
print("sprite", len(parts))
