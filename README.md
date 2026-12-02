# Elegantly Yours Bouquets

Sample website for Elegantly Yours Bouquets (Facebook: "Elegantly Yours Bouquets", page category "Handmade Bridal Bouquets"). The business makes handcrafted bridal bouquets and wedding centrepieces from silk and foam roses, lace, pearls and crystal brooches, in Roodepoort, Gauteng.

Live: https://obsidianstudiodesigns.github.io/Elegantly-Yours-Bouquets/

- Static HTML, CSS and JavaScript with no build step, hosted on GitHub Pages from `main`.
- Content from the Facebook page: phone/WhatsApp 083 272 6115, elegantlyyoursbouquets@gmail.com, Instagram @elegantlyyoursbouquets, Roodepoort location, the logo line "Luxury handcrafted lace bridal bouquets" and the post about using artificial foam and silk flowers that never wilt.
- The enquiry form has no backend. It opens WhatsApp to 083 272 6115 with the details filled in.
- Wording follows the client's notes (`Bouquets/Notes_261127_125859.pdf`, 27 Nov 2026).
- Photos: the three collections (Lace only, Flowers only, Lace and flowers) and the centrepieces rail use the client's own photo folders from `Bouquets/*.zip` (not in git). `tools/build_gallery.py` picks, crops and converts them and writes the gallery markup into `index.html`. Near-duplicate shots were left out, and the table centrepieces from the Flowers folder sit in the Centrepieces section. No AI-generated images: at the client's request (WhatsApp, 2 Dec 2026) every photo on the site is her own, the hero uses her logo, and `tools/build_features.py` builds the single photos (intro, How it works, Why, lace texture).
- `tools/build_logo.py` lifts the logo off its white background; `tools/build_wordmark.py` pulls the gold "Elegantly Yours" script out as a one-colour mask, which the header and footer tint with CSS so it works in light and dark mode.
- `tools/build_assets.py` makes the WebP images, logo files, favicons, the WhatsApp/social share image (`assets/img/og-share.jpg`) and the icon sprite from the raw files in `_source/` (not in git).
- `tools/build_pages.py` makes the privacy policy (POPIA), terms, 404, robots.txt, sitemap.xml and the manifest, and pastes the icon sprite into the pages.
- Look: pearl lace and dusty rose, taken from the lace tablecloths and silk roses in the client's photos. Follows the visitor's light or dark setting. Fonts: Bodoni Moda and Jost, self-hosted (OFL). Icons: Phosphor (MIT).

## To confirm with the client

- The original file of the bride photo she chose (pink bouquet with lace collar and pearl drape). `feature-bride` uses her closest bride photo until it arrives.
- Photos for "Our latest designs and events" as she finishes them: add a `latest` list to `tools/build_gallery.py`; the empty grid is hidden until then.
- Her .co.za address once the domain is set up (she wants it under "Elegantly Yours", not "Bouquets"). Gmail stays on the site meanwhile.

- Prices or "from" prices, and how far ahead brides should order.
- Whether they deliver, and where (the site currently says "collect in Roodepoort, or ask about delivery elsewhere in Gauteng").
- Other items they make (buttonholes, corsages, flower-girl wands, hair pieces) to list.
- Real photos of a bride with a bouquet and of the maker at work, to replace the generated images.
- Custom domain, if wanted.

Designed by [Obsidian Studio Designs](https://obsidianstudiodesigns.co.za/).
