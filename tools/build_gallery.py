"""Build the client's collection photos (from the Bouquets/*.zip folders, unzipped into
_source/bouquets/) into WebP and write the gallery markup into index.html between
<!--gallery:NAME:start--> and <!--gallery:NAME:end--> markers.

Collections follow the client's folders: lace only, flowers only, lace and flowers,
plus the centrepiece photos for the centrepieces rail."""
from pathlib import Path
import html
import re

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_source" / "bouquets"
IMG = ROOT / "assets" / "img" / "work"
IMG.mkdir(parents=True, exist_ok=True)

LACE = "Lace only with rhinestone and accessories"
FLOW = "Flowers bouquets"
BOTH = "Flowers and Lace"


def f(stamp):
    return f"WhatsApp Image 2026-11-30 at {stamp}.jpeg"


# (folder, file, crop (l,t,r,b fractions) or None, alt text)
COLLECTIONS = {
    "lace": [
        (LACE, f("11.05.52"), None, "Burgundy lace ball bouquet covered in pearls, crystal flowers and rhinestone brooches"),
        (LACE, f("11.05.54 (1)"), (0, 0, .745, 1), "A bride holding a burgundy lace and pearl ball bouquet"),
        (LACE, f("11.05.55 (2)"), None, "White lace ball bouquet with pearls, crystals and a silver rhinestone collar"),
        (LACE, f("11.05.55 (1)"), None, "Blush pink lace bouquet with pearl sprays and a satin bow"),
        (LACE, f("11.05.55"), None, "A bride in a lace gown holding a white crystal and pearl lace bouquet"),
        (LACE, f("11.05.53 (1)"), None, "Burgundy lace bouquet with pearl strands and a diamante handle"),
        (LACE, f("11.05.57"), None, "A bride holding a blush pink lace bouquet with a satin ribbon"),
        (LACE, f("11.05.56"), None, "White pearl and lace ball bouquet with rhinestone brooches"),
        (LACE, f("11.05.54"), None, "Burgundy lace bouquet with a lace-wrapped handle"),
        (LACE, f("11.05.56 (1)"), None, "White lace bouquet with pearls, crystals and a diamante handle"),
        (LACE, f("11.05.55 (3)"), None, "White lace bouquet displayed on a mirrored stand on a candlelit table"),
        (LACE, f("11.05.56 (3)"), None, "Pink lace bouquet with pearls and a ribbon handle"),
    ],
    "flowers": [
        (FLOW, f("11.22.17 (1)"), None, "A bride holding a peach and ivory flower bouquet"),
        (FLOW, f("11.22.17"), None, "Peach and coral flower bouquet with a pearl collar and ivory satin bow"),
        (FLOW, f("11.22.18 (1)"), None, "Peach, blush and ivory flower bouquet with a pearl-wrapped handle"),
        (FLOW, f("11.22.19 (2)"), None, "Peach, pink and ivory flower bouquet with brooches on a pearl handle"),
        (FLOW, f("11.22.17 (2)"), None, "Peach rose bouquet with pearl drapes and long ivory ribbons"),
        (FLOW, f("11.22.19 (1)"), None, "Coral, plum and pink flower bouquet with a rhinestone handle"),
    ],
    "both": [
        (BOTH, f("11.26.02 (1)"), None, "A bride holding a pink and lilac rose bouquet with a lace and pearl collar"),
        (BOTH, f("11.26.02 (2)"), None, "Pink and lilac roses set into a silver lace collar with a diamante handle"),
        (BOTH, f("11.26.02 (3)"), None, "Lilac and blush rose bouquet over a lace and pearl collar"),
        (BOTH, f("11.26.03 (1)"), None, "Lilac and ivory flowers above a ruffled lace collar with pearl drapes"),
        (BOTH, f("11.26.02 (4)"), None, "Mauve and pink rose bouquet with a beaded lace collar and diamante handle"),
        (BOTH, f("11.26.03 (2)"), None, "Blush, lilac and plum flowers with a lace collar and pearl strands"),
    ],
    "tables": [
        (FLOW, f("11.22.13"), None, "Tall centrepiece of pink and white roses with crystal drops on a round mirror base"),
        (FLOW, f("11.22.16"), None, "Sage, ivory and white flower centrepiece with pearls on a metal stand"),
        (FLOW, f("11.22.19"), None, "Peach and pink flower centrepiece on a pearl stem and mirror base, on a candlelit table"),
        (BOTH, f("11.26.00"), None, "Red flower centrepiece on a pearl stand with a mirrored base"),
        (FLOW, f("11.22.15 (1)"), None, "Sage green and ivory rose centrepiece above a pearl-edged mirror"),
        (FLOW, f("11.22.18"), None, "Sage, grey and ivory centrepiece in a rhinestone vase"),
        (FLOW, f("11.22.19 (4)"), None, "Pink and white rose centrepiece with brooches on a mirrored base"),
        (BOTH, f("11.26.02"), None, "Red flowers on a wire stand over a pearl-trimmed mirror base"),
        (FLOW, f("11.22.14"), None, "Pink and white roses on a tall glass vase over a pearl-edged mirror"),
        (FLOW, f("11.22.13 (1)"), None, "White and pink rose centrepiece with brooches and crystal scatter"),
    ],
}


def build():
    out = {}
    for name, items in COLLECTIONS.items():
        rows = []
        for i, (folder, file, crop, alt) in enumerate(items, 1):
            im = ImageOps.exif_transpose(Image.open(SRC / folder / file)).convert("RGB")
            if crop:
                l, t, r, b = crop
                im = im.crop((int(im.width * l), int(im.height * t), int(im.width * r), int(im.height * b)))
            slug = f"{name}-{i:02d}"
            sizes = {}
            for label, w in (("lg", 1100), ("sm", 560)):
                w = min(w, im.width)
                h = round(im.height * w / im.width)
                im.resize((w, h), Image.LANCZOS).save(IMG / f"{slug}-{label}.webp", "WEBP", quality=80, method=6)
                sizes[label] = (w, h)
            rows.append((slug, sizes, alt))
        out[name] = rows
        print(name, len(rows))
    return out


def grid_markup(rows, group):
    parts = []
    for slug, s, alt in rows:
        a = html.escape(alt, quote=True)
        w, h = s["sm"]
        parts.append(
            f'        <figure class="shot">\n'
            f'          <button class="tile-btn" type="button" data-lightbox="assets/img/work/{slug}-lg.webp" data-group="{group}" data-caption="{a}">\n'
            f'            <img src="assets/img/work/{slug}-sm.webp" srcset="assets/img/work/{slug}-sm.webp {w}w, assets/img/work/{slug}-lg.webp {s["lg"][0]}w" '
            f'sizes="(max-width: 760px) 50vw, 25vw" width="{w}" height="{h}" alt="{a}" loading="lazy">\n'
            f'          </button>\n'
            f'        </figure>'
        )
    return "\n".join(parts)


def rail_markup(rows):
    parts = []
    for slug, s, alt in rows:
        a = html.escape(alt, quote=True)
        w, h = s["sm"]
        parts.append(
            f'      <figure class="slide">\n'
            f'        <button class="tile-btn" type="button" data-lightbox="assets/img/work/{slug}-lg.webp" data-group="tables" data-caption="{a}">\n'
            f'          <img src="assets/img/work/{slug}-sm.webp" srcset="assets/img/work/{slug}-sm.webp {w}w, assets/img/work/{slug}-lg.webp {s["lg"][0]}w" '
            f'sizes="(max-width: 760px) 78vw, 34vw" width="{w}" height="{h}" alt="{a}" loading="lazy">\n'
            f'        </button>\n'
            f'      </figure>'
        )
    return "\n".join(parts)


def inject(data):
    idx = ROOT / "index.html"
    page = idx.read_text(encoding="utf-8")
    for name, rows in data.items():
        body = rail_markup(rows) if name == "tables" else grid_markup(rows, name)
        page, n = re.subn(
            rf"(<!--gallery:{name}:start-->).*?(<!--gallery:{name}:end-->)",
            lambda m: f"{m.group(1)}\n{body}\n        {m.group(2)}",
            page, flags=re.S,
        )
        assert n == 1, f"marker for {name} not found"
    idx.write_text(page, encoding="utf-8")
    print("index.html updated")


if __name__ == "__main__":
    inject(build())
