"""/car-rental/ = the MY WAY Rent a Car home page (templates/myway_home.html), used as-is.

Only paths and links are adjusted so it works inside rhodestravelers.com:
assets -> ../media/rental/, pages that exist only on the MY WAY site are dropped or pointed
to the matching Rhodes Travellers page, and the Rhodes Travellers analytics beacon is added.
"""
import os
import re

ASSETS = "../media/rental/"
BEACON = ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
          'data-cf-beacon=\'{"token": "f1d7cadb527c4a8ca39943a8f48789b6"}\'></script>')
# MY WAY sub-pages -> Rhodes Travellers pages
LINKS = {
    "rhodes-travel-guide/index.html": "../",
    "privacy-policy/index.html": "../privacy/",
    "cookie-policy/index.html": "../privacy/",
    "legal-notice/index.html": "../terms/",
    "rental-terms/index.html": "../terms/",
    "accessibility/index.html": "../accessibility/",
}


def build_cars(css, site, site_dir, templates_dir):
    h = open(os.path.join(templates_dir, "myway_home.html"), encoding="utf-8").read()
    url = site.rstrip("/") + "/car-rental/"

    # assets live in /media/rental/
    h = re.sub(r'(["\'(])assets/', r"\1" + ASSETS, h)
    h = h.replace('"logo.png"', '"' + ASSETS + 'logo.png"')

    # head: our address, no hreflang to MY WAY language pages
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", h)
    h = h.replace('<link rel="canonical" href="https://www.rhodesrentalcar.com/">', '<link rel="canonical" href="%s">' % url)
    h = h.replace('<meta property="og:url" content="https://www.rhodesrentalcar.com/">', '<meta property="og:url" content="%s">' % url)
    h = h.replace('content="%sdrive-your-way-banner.webp"' % ASSETS, 'content="%s/media/rental/drive-your-way-banner.webp"' % site.rstrip("/"))

    # language menu points at MY WAY pages that aren't part of this site
    h = re.sub(r'\s*<details class="lang">.*?</details>', "", h, flags=re.S)
    # footer SEO link rows (car types / delivery areas) point at MY WAY-only pages
    h = re.sub(r'<div class="wrap legal-links seo-links">.*?</div>', "", h, flags=re.S)
    for a, b in LINKS.items():
        h = h.replace('href="%s"' % a, 'href="%s"' % b)
    h = h.replace('>Rhodes guide<', '>Rhodes Travellers guide<')
    # any other relative page link left -> the same page on the MY WAY site
    h = re.sub(r'href="([a-z][a-z0-9-]*/)index\.html"', r'href="https://www.rhodesrentalcar.com/\1"', h)

    # thin strip back to the Rhodes Travellers guide
    strip = ('<div style="background:#061b39;color:#dbe7f7;font:600 14px/1.3 Manrope,Arial,sans-serif;text-align:center;padding:8px 16px">'
             '<a href="../" style="color:#fff;font-weight:800;text-decoration:underline;text-underline-offset:3px">&larr; Rhodes Travellers</a>'
             ' &nbsp;·&nbsp; Car rental by our partner MY WAY Rent a Car</div>\n')
    h = h.replace('<header class="top">', strip + '<header class="top">', 1)
    h = h.replace("</body>", BEACON + "\n</body>", 1)

    out = os.path.join(site_dir, "car-rental")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(h)
    return [url]
