"""Extract the gold "Elegantly Yours" script from the logo as a one-colour alpha mask.
The site tints it with CSS (mask-image) so it works in light and dark mode."""
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
im = np.asarray(Image.open(ROOT / "_source/fb/logo.jpg").convert("RGB")).astype(np.float32) / 255
y0, y1 = 585, 915
reg = im[y0:y1]
r, g, b = reg[..., 0], reg[..., 1], reg[..., 2]
mx, mn = reg.max(2), reg.min(2)
L = (mx + mn) / 2
d = mx - mn + 1e-6
h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
s = d / (1 - abs(2 * L - 1) + 1e-6)
gold = (h > 22) & (h < 52) & (L < 0.82)
alpha = np.clip(((1 - mn) - 0.06) / 0.6, 0, 1) * gold
# the bouquet stems and ribbon tail dip into the script between x 420..760, y < 130
yy, xx = np.mgrid[0:reg.shape[0], 0:reg.shape[1]]
box = (xx > 420) & (xx < 770) & (yy < 132)
alpha[box & ~((L < 0.6) & (s > 0.35) & (h > 28) & (h < 48))] = 0
m = Image.fromarray((alpha * 255).astype(np.uint8), "L")
bb = m.point(lambda v: 255 if v > 24 else 0).getbbox()
m = m.crop((bb[0] - 4, max(0, bb[1] - 4), bb[2] + 4, bb[3] + 4))
a = np.asarray(m).copy()
a[:62, 400:690] = 0  # last ribbon specks above the script
m = Image.fromarray(a, "L")
out = Image.new("RGBA", m.size, (40, 30, 36, 255))
out.putalpha(m)
out.save(ROOT / "_source/logo/script-mask.png")
prev = Image.new("RGB", m.size, (246, 244, 243))
prev.paste(out, (0, 0), out)
prev.save(ROOT / "_source/logo/script-preview.jpg")
print(m.size)
