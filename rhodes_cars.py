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


from rhodes_articles import GROUP_URL, FB_SVG

RT_HEAD = """<link rel="stylesheet" href="../fonts/fonts.css">
<style>
  .rt-bar { position: sticky; top: 0; z-index: 60; background: #0B2A4A; color: #fff; font-family: "Figtree", system-ui, sans-serif; }
  .rt-bar .rt-wrap { max-width: 1180px; margin: 0 auto; padding: 0 20px; display: flex; align-items: center; gap: 20px; height: 56px; }
  .rt-brand { font-family: "Marcellus", "Times New Roman", serif; font-size: 21px; color: #fff; text-decoration: none; white-space: nowrap; display: inline-flex; align-items: center; gap: 10px; flex-shrink: 0; }
  .rt-brand img { width: 38px; height: 38px; border-radius: 50%; }
  .rt-bar nav { display: flex; gap: 4px; overflow-x: auto; scrollbar-width: none; margin-inline-start: auto; }
  .rt-bar nav::-webkit-scrollbar { display: none; }
  .rt-bar nav a { text-decoration: none; font-size: 15px; font-weight: 500; padding: 6px 12px; border-radius: 999px; white-space: nowrap; color: rgba(255,255,255,.82); }
  .rt-bar nav a:hover { color: #fff; background: rgba(255,255,255,.1); }
  .rt-bar nav a[aria-current="page"] { color: #0B2A4A; background: #fff; }
  .rt-fb { display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px; border-radius: 50%; color: #fff; background: #1565D8; flex-shrink: 0; }
  .rt-bar a:focus-visible, .rt-foot a:focus-visible { outline: 3px solid #ffbf00; outline-offset: 2px; }
  header.top { top: 56px !important; }
  html { scroll-padding-top: 140px !important; }
  .rt-foot { background: #0B2A4A; color: #dbe7f7; font: 15px/1.5 "Figtree", system-ui, sans-serif; text-align: center; padding: 22px 20px; }
  .rt-foot a { color: #fff; font-weight: 600; }
  @media (max-width: 760px) {
    .rt-brand span { display: none; }
    .rt-bar .rt-wrap { gap: 10px; padding: 0 12px; }
    .rt-bar nav a { font-size: 14px; padding: 6px 9px; }
    html { scroll-padding-top: 130px !important; }
  }
</style>
"""
RT_BAR = """<header class="rt-bar">
  <div class="rt-wrap">
    <a class="rt-brand" href="../" aria-label="Rhodes Travellers home"><img src="../img/logo-160.webp" width="38" height="38" alt=""><span>Rhodes Travellers</span></a>
    <nav aria-label="Rhodes Travellers sections"><a href="../">Trip planner</a><a href="../guides/">Guides</a><a href="../flights/">Flights</a><a href="../fly/">Yalla Fly</a><a href="./" aria-current="page">Car rental</a><a href="../#do">Things to do</a></nav>
    <a class="rt-fb" href="%s" target="_blank" rel="noopener" aria-label="Rhodes Travellers on Facebook" title="Rhodes Travellers on Facebook">%s</a>
  </div>
</header>
<script>(function () { var n = document.querySelector(".rt-bar nav"), a = n && n.querySelector("[aria-current]"); if (a) n.scrollLeft = a.offsetLeft - n.offsetLeft - (n.clientWidth - a.offsetWidth) / 2; })();</script>
""" % (GROUP_URL, FB_SVG)
RT_FOOT = """<div class="rt-foot">Car rental on Rhodes Travellers is provided by our partner MY WAY Rent a Car. &nbsp;
<a href="../">Rhodes Travellers</a> · <a href="../about/">About</a> · <a href="../privacy/">Privacy</a> · <a href="../terms/">Terms</a> · <a href="../accessibility/">Accessibility</a></div>
"""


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

    # WhatsApp messages say where the customer came from, so MY WAY can count enquiries from this site
    h = h.replace("Hi%20MY%20WAY%21", "Hi%20MY%20WAY%21%20%28via%20Rhodes%20Travellers%29")
    h = h.replace("Hi MY WAY! I would like", "Hi MY WAY! (via Rhodes Travellers) I would like")

    # Rhodes Travellers site header on top (same as every other page), MY WAY header sticks under it
    h = h.replace("</head>", RT_HEAD + "</head>", 1)
    h = h.replace('<header class="top">', RT_BAR + '<header class="top">', 1)
    h = h.replace("</footer>", "</footer>\n" + RT_FOOT, 1)
    h = h.replace("</body>", BEACON + "\n</body>", 1)

    out = os.path.join(site_dir, "car-rental")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(h)
    return [url]
