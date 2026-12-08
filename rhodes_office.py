"""The MY WAY office photo behind the car picker on /car-rental/.

Source: assets_src/myway-office/*.png (the owner's photo of the office at the airport).
Each build makes, in site/media/rental/:
  office-front.webp (2000 px) and office-front-s.webp (1100 px): the photo with the rods and the
  concrete post on the roof painted out, and the neighbouring building on the right replaced by sky,
  the distant shore and open ground;
Needs numpy, opencv-python-headless and Pillow; without them nothing is made and the page keeps its
plain background.
"""
import glob
import os

SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets_src", "myway-office")
OUTS = ("office-front.webp", "office-front-s.webp")
# office-clean.*: the photo after the steps below and an AI edit (Magnific) that took out the parked
# cars, the man at the door and the pole; when it is there it is used as it is
CLEAN = "office-clean"


def make_office_assets(out_dir):
    if all(os.path.exists(os.path.join(out_dir, f)) for f in OUTS):
        return True
    clean = sorted(glob.glob(os.path.join(SRC_DIR, CLEAN + ".*")))
    if clean:
        try:
            from PIL import Image
        except Exception as e:
            print("office photo: skipped (%s)" % e)
            return False
        res = Image.open(clean[0]).convert("RGB")
        try:
            res = remove_flag(res)
        except Exception as e:   # numpy missing: keep the photo as it is
            print("office photo: flag kept (%s)" % e)
        save_all(res, out_dir)
        print("office photo: made %s from %s" % (", ".join(OUTS), os.path.basename(clean[0])))
        return True
    srcs = sorted(glob.glob(os.path.join(SRC_DIR, "*.png")) + glob.glob(os.path.join(SRC_DIR, "*.jpg")))
    if not srcs:
        return False
    try:
        import numpy as np
        import cv2
        from PIL import Image, ImageDraw, ImageFilter
    except Exception as e:
        print("office photo: skipped (%s)" % e)
        return False
    src = np.array(Image.open(srcs[0]).convert("RGB")).astype(np.float32)
    H, W, _ = src.shape
    if (W, H) != (2928, 1644):   # the coordinates below are for this photo
        print("office photo: unexpected size %sx%s, skipped" % (W, H))
        return False
    im = src.astype(int)

    # 1) roof: paint out rods, pipe and the concrete post above the roof line with the surrounding sky
    def roof(x):
        col = im[:, x]
        for y in range(150, 600):
            r, g, b = col[y]
            if r > 200 and g > 200 and b > 200 and abs(b - r) < 35 and all(min(col[y + k]) > 190 for k in range(1, 8)):
                return y
        return None
    x0, x1 = 430, 2200
    rs = np.array([roof(x) or 0 for x in range(x0, x1)], float)
    rs[rs == 0] = np.nan
    sm = np.array([np.nanmedian(rs[max(0, i - 60):i + 60]) for i in range(len(rs))])
    sm = np.where(np.isnan(sm), 375, sm)
    ymax = int(sm.max()) + 2
    r, g, b = src[..., 0], src[..., 1], src[..., 2]
    plain = (b > 165) & (b - r > 62) & (g - r > 25)
    plain &= np.abs(np.diff(src.mean(2), axis=1, prepend=0)) < 6
    obj = (~plain).astype(np.uint8)
    obj[ymax:, :] = 0
    lim = np.zeros((H, W), np.uint8)
    for i, x in enumerate(range(x0, x1)):
        lim[60:int(sm[i]) - 2, x] = 1
    obj &= lim
    obj = cv2.dilate(obj, np.ones((21, 21), np.uint8)) & lim
    clean = (plain & (obj == 0)).astype(np.float32)
    clean[ymax:] = 0
    num = cv2.GaussianBlur(src * clean[..., None], (0, 0), 45)
    den = cv2.GaussianBlur(clean, (0, 0), 45)[..., None]
    est = num / np.maximum(den, 1e-3)
    alpha = np.clip(cv2.GaussianBlur(obj.astype(np.float32), (0, 0), 2.5)[..., None] * 1.6, 0, 1)
    rng = np.random.default_rng(2)
    img = src * (1 - alpha) + (est + rng.normal(0, 1.2, src.shape).astype(np.float32)) * alpha

    # 2) the neighbouring building on the right -> sky, distant shore, open ground
    fill = img.copy()
    X0 = 2395
    rng = np.random.default_rng(5)
    xs = np.arange(X0, W) - 2370
    for y in range(0, 728):
        med = np.median(img[y, 2200:2390], axis=0)
        slope = np.clip((np.median(img[y, 2350:2390], axis=0) - np.median(img[y, 2200:2240], axis=0)) / 150.0, -0.03, 0.03)
        fill[y, X0:] = med[None, :] + slope[None, :] * xs[:, None]

    def tile(dst_rows, tex):
        x, k = X0, 0
        while x < W:
            t = tex if k % 2 else tex[:, ::-1]
            w = min(t.shape[1], W - x)
            fill[dst_rows, x:x + w] = t[:, :w]
            x += w
            k += 1
    tile(slice(728, 802), img[728:802, 2330:2395])
    ftex = img[805:880, 2105:2150]
    tile(slice(802, 877), ftex)
    asph = np.median(img[905:940, 2110:2180].reshape(-1, 3), axis=0)
    field = np.median(ftex.reshape(-1, 3), axis=0)
    for y in range(877, 1095):
        t = min(1, (y - 877) / 50)
        fill[y, X0:] = field * (1 - t) + asph * t
    fill[877:1095, X0:] += rng.normal(0, 3, fill[877:1095, X0:].shape).astype(np.float32)
    fill[:728, X0:] += rng.normal(0, 1.2, fill[:728, X0:].shape).astype(np.float32)
    fill[728:1095, X0:] = cv2.GaussianBlur(fill[728:1095, X0:], (0, 0), 1.5)
    mask = np.zeros((H, W), np.float32)
    mask[:880, X0:] = 1
    mask[880:1088, 2735:] = 1
    mask = cv2.GaussianBlur(mask, (0, 0), 3)
    ramp = np.clip((np.arange(W) - (X0 - 10)) / 60.0, 0, 1)
    mask[802:880, :] = np.minimum(mask[802:880, :], ramp[None, :])
    res = Image.fromarray(np.clip(img * (1 - mask[..., None]) + fill * mask[..., None], 0, 255).astype(np.uint8))

    save_all(res, out_dir)
    print("office photo: made %s" % ", ".join(OUTS))
    return True


def save_all(res, out_dir):
    """The two background sizes from the finished photo (any width, same framing)."""
    from PIL import Image
    W, H = res.size
    os.makedirs(out_dir, exist_ok=True)
    res.resize((2000, round(2000 * H / W)), Image.LANCZOS).save(os.path.join(out_dir, "office-front.webp"), "WEBP", quality=80)
    res.resize((1100, round(1100 * H / W)), Image.LANCZOS).save(os.path.join(out_dir, "office-front-s.webp"), "WEBP", quality=78)


def remove_flag(res):
    """Paint out the feather flag (and the car parked behind it) left of the building; coordinates for the 2000 px cleaned photo."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    a = np.array(res.convert("RGB")).astype(np.float32)
    k = res.size[0] / 2000.0
    K = lambda v: int(round(v * k))
    X0 = K(141)
    out = a.copy()
    rng = np.random.default_rng(7)
    m = Image.new("L", res.size, 0); dm = ImageDraw.Draw(m)
    def tile(r0, r1, sx0, sx1, x1):
        tex = a[r0:r1, sx0:sx1]
        x, n = x1, 0
        while x > X0:
            t = tex[:, ::-1] if n % 2 == 0 else tex
            w = min(t.shape[1], x - X0)
            out[r0:r1, x - w:x] = t[:, t.shape[1] - w:]
            x -= w; n += 1
    # sky above the balcony line, then beside the balcony
    for (r0, r1, sx0, sx1, x1) in ((K(392), K(424), K(280), K(312), K(372)), (K(424), K(505), K(280), K(312), K(314))):
        for y in range(r0, r1):
            out[y, X0:x1] = np.median(a[y, sx0:sx1], axis=0) + rng.normal(0, 1.0, (x1 - X0, 3))
        dm.rectangle([X0 + 2, r0, x1 - 2, r1], fill=255)
    # distant shore band, lot (gradient), ground
    tile(K(505), K(556), K(278), K(352), K(356)); dm.rectangle([X0 + 2, K(505), K(354), K(556)], fill=255)
    # the lot behind: concrete from in front of the building, a little darker towards the horizon
    con = a[K(735):K(845), K(420):K(700)]
    for y in range(K(556), K(716)):
        row = con[(y - K(556)) % con.shape[0], :K(366) - X0]
        t = (K(716) - y) / float(K(716) - K(556))
        out[y, X0:K(366)] = row * (1 - 0.1 * t)
    dm.rectangle([X0 + 2, K(556), K(364), K(716)], fill=255)
    tile(K(716), K(850), K(282), K(366), K(372)); dm.rectangle([X0 + 2, K(716), K(370), K(846)], fill=255)
    reg = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6 * k))
    m = m.filter(ImageFilter.GaussianBlur(2.5 * k))
    reg = reg.filter(ImageFilter.GaussianBlur(0.8 * k))
    return Image.composite(reg, res.convert("RGB"), m)


# hand-drawn repairs, in the pixels of the 1100px-wide pictures in media/rental/cut/
CAR_FIX = {
    # studio white seen through the windscreen
    "mercedes-vito.webp": {"glass": [[(346, 72), (381, 62), (369, 184), (260, 186), (271, 128)]]},
    "suzuki-alto.webp": {"glass": [[(352, 200), (420, 156), (500, 131), (547, 119), (552, 128), (533, 202), (503, 228),
                                    (478, 246), (352, 247)]]},
}


def _poly(poly, W, H):
    from PIL import Image, ImageDraw
    import numpy as np
    pm = Image.new("L", (W, H), 0)
    ImageDraw.Draw(pm).polygon(poly, fill=255)
    return np.array(pm) > 0


def _grow(mask, px):
    from PIL import Image, ImageFilter
    import numpy as np
    return np.array(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(px))) > 0


def make_car_cuts(src_dir, out_dir):
    """Car pictures for the picker, cleaned for a photo background: see-through glass filled from the glass around it,
    body paint that was cut away put back (CAR_FIX), and the cut-out edge softened. Returns True when done."""
    try:
        import numpy as np
        from PIL import Image, ImageDraw, ImageFilter
    except Exception as e:
        print("car pictures: kept as they are (%s)" % e)
        return False
    try:
        import cv2
    except Exception:
        cv2 = None
    if not os.path.isdir(src_dir):
        return False
    os.makedirs(out_dir, exist_ok=True)
    for f in sorted(os.listdir(src_dir)):
        if not f.endswith(".webp"):
            continue
        dst = os.path.join(out_dir, f)
        if os.path.exists(dst):
            continue
        im = Image.open(os.path.join(src_dir, f)).convert("RGBA")
        a = np.array(im).astype(np.float32)
        rgb, al = a[..., :3].copy(), a[..., 3].copy()
        H, W = al.shape
        fix = CAR_FIX.get(f, {})
        lum = rgb.mean(axis=2)
        # 1) body paint that was cut away: plain paint, lightly shaded
        for poly in fix.get("paint", []):
            pm = _poly(poly, W, H)
            hole = pm & (al < 250)
            ref = _grow(pm, 41) & ~hole & (al > 250) & (lum > 185)
            base = np.median(rgb[ref], axis=0) if ref.any() else np.array([232, 232, 232], np.float32)
            hole |= _grow(hole, 9) & pm & (lum > 60) & (lum < base.mean() - 15)   # dark seam left by the cut
            ys, xs = np.nonzero(pm)
            y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
            yy, xx = np.mgrid[0:H, 0:W]
            shade = 0.94 + 0.06 * np.clip((yy - y0) / max(1, y1 - y0), 0, 1) - 0.03 * np.clip((x1 - xx) / max(1, x1 - x0), 0, 1)
            rgb = np.where(hole[..., None], base[None, None, :] * shade[..., None], rgb)
            al = np.where(hole, 255, al)
        # 2) the car's outline, windows included
        m = Image.fromarray(((al > 12) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
        big = Image.new("L", (W + 2, H + 2), 0)
        big.paste(m, (1, 1))
        ImageDraw.floodfill(big, (0, 0), 128)
        sil = np.array(big)[1:-1, 1:-1] != 128
        band = _grow(~sil, 7)                      # the soft outer edge keeps its own transparency
        mask = sil & ~band & (al < 250)            # see-through holes
        for poly in fix.get("glass", []):          # studio white seen through glass
            pm = _poly(poly, W, H)
            g = _grow(pm & ((lum > 150) | (al < 250)), 5) & pm
            mask |= g
        if mask.any():
            src = rgb.clip(0, 255).astype(np.uint8)
            if cv2 is not None:
                fill = cv2.inpaint(np.ascontiguousarray(src[..., ::-1]), (mask * 255).astype(np.uint8), 11,
                                   cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32)
                fill = np.array(Image.fromarray(fill.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32)
            else:
                fill = np.broadcast_to(np.array([48, 54, 63], np.float32), rgb.shape)
            rgb = np.where(mask[..., None], fill, rgb)
            al = np.where(mask, 255, al)
        out = Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), "RGBA")
        r, g_, b, al2 = out.split()
        al2 = al2.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.3))
        Image.merge("RGBA", (r, g_, b, al2)).save(dst, "WEBP", quality=88)
    return True


# phones get a lighter copy of the hero video (540 px wide, ~0.5 MB instead of 1.3 MB);
# made with the ffmpeg that comes with the imageio-ffmpeg package, or the system one
HERO_SRC, HERO_MOBILE = "office-hero-16s-optimized.mp4", "office-hero-16s-mobile.mp4"


def make_mobile_hero(out_dir):
    import shutil, subprocess
    src, dst = os.path.join(out_dir, HERO_SRC), os.path.join(out_dir, HERO_MOBILE)
    if os.path.exists(dst) or not os.path.exists(src):
        return os.path.exists(dst)
    exe = shutil.which("ffmpeg")
    if not exe:
        try:
            import imageio_ffmpeg
            exe = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception as e:
            print("mobile hero video: skipped (%s)" % e)
            return False
    cmd = [exe, "-y", "-v", "error", "-i", src, "-vf", "scale=540:-2,fps=24", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "29", "-profile:v", "main", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", dst]
    try:
        subprocess.run(cmd, check=True, timeout=300)
    except Exception as e:
        print("mobile hero video: failed (%s)" % e)
        if os.path.exists(dst):
            os.remove(dst)
        return False
    print("mobile hero video: %d KB" % (os.path.getsize(dst) // 1024))
    return True
