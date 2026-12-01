"""Lighter photos: serve WebP instead of the big JPGs in <img> tags.

`python3 rhodes_img.py` makes the WebP files next to each JPG in site/img (needs Pillow; run locally, the files are
committed). The build then calls optimize(site), which rewrites <img>/<source> tags in the built HTML, but only for
photos whose WebP files exist. og:image and structured data keep the JPGs.

  NAME-800.webp   800 px wide, for cards and other images shown small (lazy-loaded)
  NAME-full.webp  same size as the JPG, for the big hero photos
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "site", "img")
CARD_SIZES = "(max-width: 640px) 92vw, 440px"


def make(quality=74):
    from PIL import Image
    before = after = 0
    for f in sorted(glob.glob(os.path.join(IMG, "*.jpg"))):
        base = f[:-4]
        im = Image.open(f).convert("RGB")
        before += os.path.getsize(f)
        full = base + "-full.webp"
        im.save(full, "WEBP", quality=quality, method=6)
        if im.width > 900:
            small = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
            small.save(base + "-800.webp", "WEBP", quality=quality + 4, method=6)
            after += os.path.getsize(base + "-800.webp")
        else:
            after += os.path.getsize(full)
    print("JPG %d KB -> card WebP %d KB" % (before // 1024, after // 1024))


def _has(name, suffix):
    return os.path.exists(os.path.join(IMG, name + suffix))


def _img(m):
    tag = m.group(0)
    src = re.search(r'\ssrc="([^"]*?)img/([\w-]+)\.jpg"', tag)
    if not src:
        return tag
    pre, name = src.group(1), src.group(2)
    if "srcset=" in tag:  # hero photos: same sizes, WebP files
        return re.sub(r'img/([\w-]+)\.jpg', lambda x: "img/%s-full.webp" % x.group(1) if _has(x.group(1), "-full.webp") else x.group(0), tag)
    if 'loading="lazy"' in tag and _has(name, "-800.webp") and _has(name, "-full.webp"):
        return tag.replace(src.group(0), ' src="%simg/%s-800.webp" srcset="%simg/%s-800.webp 800w, %simg/%s-full.webp 1400w" sizes="%s"'
                           % (pre, name, pre, name, pre, name, CARD_SIZES), 1)
    if _has(name, "-full.webp"):
        return tag.replace(src.group(0), ' src="%simg/%s-full.webp"' % (pre, name), 1)
    return tag


def _source(m):
    return re.sub(r'img/([\w-]+)\.jpg', lambda x: "img/%s-full.webp" % x.group(1) if _has(x.group(1), "-full.webp") else x.group(0), m.group(0))


def optimize(site):
    n = 0
    for f in glob.glob(os.path.join(site, "**", "*.html"), recursive=True):
        if os.sep + "media" + os.sep in f:
            continue
        h = open(f, encoding="utf-8").read()
        new = re.sub(r"<img\b[^>]*>", _img, h)
        new = re.sub(r"<(?:source\b|link rel=\"preload\")[^>]*>", _source, new)
        if new != h:
            open(f, "w", encoding="utf-8").write(new)
            n += 1
    return n


if __name__ == "__main__":
    make()
