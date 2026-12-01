"""Write the privacy policy (POPIA), terms, 404, robots.txt, sitemap.xml and manifest,
and paste the Phosphor icon sprite into every page."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://obsidianstudiodesigns.github.io/Elegantly-Yours-Bouquets/"
UPDATED = "1 December 2026"
UPDATED_ISO = "2026-12-01"
SPRITE = (ROOT / "_source" / "sprite.txt").read_text()
SPRITE_BLOCK = f'<!--sprite:start--><svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{SPRITE}</svg><!--sprite:end-->'


def shell(title, desc, slug, body, robots="index, follow"):
    canon = BASE + slug
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} | Elegantly Yours Bouquets</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#f6f3f3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#191416" media="(prefers-color-scheme: dark)">
<meta name="color-scheme" content="light dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Elegantly Yours Bouquets">
<meta property="og:title" content="{title} | Elegantly Yours Bouquets">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}assets/img/og-share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/bodoni-moda-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<link rel="stylesheet" href="assets/css/pages.css">
</head>
<body class="page">
{SPRITE_BLOCK}
<a class="skip" href="#main">Skip to content</a>
<header class="site-head is-solid">
  <div class="wrap head-row">
    <a class="brand" href="./" aria-label="Elegantly Yours Bouquets, home"><span class="wordmark" aria-hidden="true"></span></a>
    <a class="back" href="./"><svg class="ic" aria-hidden="true"><use href="#i-arrow-right"/></svg>Back to the site</a>
  </div>
</header>
<main id="main" class="legal wrap">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-base">
    <p>&copy; 2026 Elegantly Yours Bouquets</p>
    <p class="foot-legal"><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of use</a></p>
    <a class="credit" href="https://obsidianstudiodesigns.co.za/" target="_blank" rel="noopener">Designed by Obsidian Studio Designs</a>
  </div>
</footer>
</body>
</html>
"""


CONTACT = ('<a href="tel:+27832726115">083 272 6115</a> (call or WhatsApp) or '
           '<a href="mailto:elegantlyyoursbouquets@gmail.com">elegantlyyoursbouquets@gmail.com</a>')

privacy = f"""
<h1>Privacy policy</h1>
<p class="updated">Last updated {UPDATED}</p>
<p>This policy explains how Elegantly Yours Bouquets ("we", "us") handles personal information when you use this website or contact us. We follow the Protection of Personal Information Act, 2013 (POPIA).</p>

<h2>Who we are</h2>
<p>Elegantly Yours Bouquets makes handcrafted bridal bouquets and wedding centrepieces in Roodepoort, Gauteng. You can reach us on {CONTACT}.</p>

<h2>What we collect</h2>
<p>This website has no accounts and no database. We only receive the information you choose to send us, which may include:</p>
<ul>
  <li>your name and phone number, when you WhatsApp or call us;</li>
  <li>your email address, if you email us;</li>
  <li>details about your wedding, such as the date, venue, colours, dress style and photos you share for inspiration;</li>
  <li>a delivery address, if we arrange delivery.</li>
</ul>

<h2>How the enquiry form works</h2>
<p>The enquiry form does not send anything to us or store anything on a server. When you press "Send on WhatsApp", your browser opens WhatsApp with a message already written. Nothing is shared until you press send in WhatsApp yourself. WhatsApp is run by WhatsApp LLC (part of Meta) under its own privacy policy.</p>

<h2>Why we use your information</h2>
<ul>
  <li>to answer your enquiry and prepare a quote;</li>
  <li>to design and make your bouquet or centrepieces, and send you progress photos;</li>
  <li>to arrange collection or delivery;</li>
  <li>to keep basic records needed for invoicing and tax.</li>
</ul>
<p>We do not sell your information or use it for unrelated marketing.</p>

<h2>Photos of our work</h2>
<p>We photograph the bouquets and centrepieces we make and may share them on this website, Facebook and Instagram. We do not post photos of you or your wedding without your permission.</p>

<h2>Cookies and analytics</h2>
<p>This website does not use advertising or tracking cookies and does not run analytics. It is hosted on GitHub Pages, which may keep standard server logs (such as IP addresses) for security purposes.</p>

<h2>How long we keep it</h2>
<p>We keep enquiry and order details only as long as we need them to provide the service and meet legal and tax requirements. After that we delete them.</p>

<h2>Your rights</h2>
<p>Under POPIA you may ask what personal information we hold about you, ask us to correct or delete it, or object to how we use it. Contact us using the details above. If you are not satisfied with our response, you may complain to the Information Regulator at <a href="https://inforegulator.org.za/" target="_blank" rel="noopener">inforegulator.org.za</a>.</p>

<h2>Changes</h2>
<p>We may update this policy from time to time. The date at the top shows when it last changed.</p>
"""

terms = f"""
<h1>Terms of use</h1>
<p class="updated">Last updated {UPDATED}</p>
<p>These terms apply to your use of this website. By using it you agree to them.</p>

<h2>About this website</h2>
<p>This website gives information about the handmade bouquets and centrepieces made by Elegantly Yours Bouquets in Roodepoort, Gauteng. It is not an online shop and no orders or payments are taken here.</p>

<h2>Quotes and orders</h2>
<p>Prices, deposits, timelines, collection and delivery are agreed directly with you on WhatsApp, by phone or by email before work starts. What we agree in writing at that stage applies to your order.</p>

<h2>Handmade pieces</h2>
<p>Every bouquet is made by hand from silk and foam flowers, lace, pearls and decorative brooches. Photos on this website show earlier work and some scene-setting images. Your piece will follow the design we agree on, but shades of silk flowers and embellishments can vary slightly from one batch to the next.</p>

<h2>Photos and content</h2>
<p>The photos, logo and text on this website belong to Elegantly Yours Bouquets or are used with permission. Please do not copy them for commercial use without asking.</p>

<h2>Links to other sites</h2>
<p>This website links to WhatsApp, Facebook and Instagram. Those services have their own terms and privacy policies, and we are not responsible for them.</p>

<h2>Liability</h2>
<p>We work to keep the information here accurate, but it may change without notice. To the extent the law allows, we are not liable for any loss arising from the use of this website. Nothing in these terms limits your rights under the Consumer Protection Act, 2008.</p>

<h2>Contact</h2>
<p>Questions about these terms: {CONTACT}.</p>
"""

notfound = """
<div class="nf">
  <h1>This page has wandered off</h1>
  <p>The link may be old or mistyped. The bouquets are still where we left them.</p>
  <a class="btn btn-solid" href="./">Back to the home page</a>
</div>
"""

(ROOT / "privacy.html").write_text(shell("Privacy policy", "How Elegantly Yours Bouquets handles personal information under POPIA.", "privacy.html", privacy))
(ROOT / "terms.html").write_text(shell("Terms of use", "Terms of use for the Elegantly Yours Bouquets website.", "terms.html", terms))
nf = shell("Page not found", "This page could not be found.", "404.html", notfound, robots="noindex")
# GitHub Pages serves 404.html from any depth, so use absolute asset paths there
nf = nf.replace('href="assets/', 'href="/Elegantly-Yours-Bouquets/assets/').replace('href="favicon', 'href="/Elegantly-Yours-Bouquets/favicon') \
       .replace('href="apple-touch', 'href="/Elegantly-Yours-Bouquets/apple-touch').replace('href="site.web', 'href="/Elegantly-Yours-Bouquets/site.web') \
       .replace('href="./"', 'href="/Elegantly-Yours-Bouquets/"').replace('href="privacy.html"', 'href="/Elegantly-Yours-Bouquets/privacy.html"') \
       .replace('href="terms.html"', 'href="/Elegantly-Yours-Bouquets/terms.html"')
(ROOT / "404.html").write_text(nf)

# sprite into the home page
idx = ROOT / "index.html"
html = idx.read_text()
html = re.sub(r"<!--sprite:start-->.*?<!--sprite:end-->", lambda m: SPRITE_BLOCK, html, flags=re.S)
idx.write_text(html)

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
(ROOT / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
  <url>
    <loc>{BASE}</loc>
    <lastmod>{UPDATED_ISO}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>1.0</priority>
    <image:image><image:loc>{BASE}assets/img/og-share.jpg</image:loc></image:image>
    <image:image><image:loc>{BASE}assets/img/work/lace-01-lg.webp</image:loc></image:image>
    <image:image><image:loc>{BASE}assets/img/work/flowers-02-lg.webp</image:loc></image:image>
    <image:image><image:loc>{BASE}assets/img/work/both-02-lg.webp</image:loc></image:image>
    <image:image><image:loc>{BASE}assets/img/work/tables-01-lg.webp</image:loc></image:image>
  </url>
  <url><loc>{BASE}privacy.html</loc><lastmod>{UPDATED_ISO}</lastmod><priority>0.3</priority></url>
  <url><loc>{BASE}terms.html</loc><lastmod>{UPDATED_ISO}</lastmod><priority>0.3</priority></url>
</urlset>
""")
(ROOT / "site.webmanifest").write_text("""{
  "name": "Elegantly Yours Bouquets",
  "short_name": "Elegantly Yours",
  "description": "Handmade silk bridal bouquets and centrepieces, Roodepoort.",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "background_color": "#f6f3f3",
  "theme_color": "#f6f3f3",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
""")
print("pages written")
