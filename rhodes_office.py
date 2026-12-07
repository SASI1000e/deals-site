"""The MY WAY office photo behind the car picker on /car-rental/.

Source: assets_src/myway-office/*.png (the owner's photo of the office at the airport).
Each build makes, in site/media/rental/:
  office-front.webp (2000 px) and office-front-s.webp (1100 px): the photo with the rods and the
  concrete post on the roof painted out, and the neighbouring building on the right replaced by sky,
  the distant shore and open ground;
  flag-a.webp: the big MY WAY flag cut out of the photo, so the page can make it wave.
Needs numpy, opencv-python-headless and Pillow; without them nothing is made and the page keeps its
plain background.
"""
import glob
import os

SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets_src", "myway-office")
OUTS = ("office-front.webp", "office-front-s.webp", "flag-a.webp")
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
    """The two background sizes and the waving flag, from the finished photo (any width, same framing)."""
    from PIL import Image, ImageDraw, ImageFilter
    W, H = res.size
    k = W / 2928.0   # the flag outline below is in the 2928 px original
    os.makedirs(out_dir, exist_ok=True)
    res.resize((2000, round(2000 * H / W)), Image.LANCZOS).save(os.path.join(out_dir, "office-front.webp"), "WEBP", quality=80)
    res.resize((1100, round(1100 * H / W)), Image.LANCZOS).save(os.path.join(out_dir, "office-front-s.webp"), "WEBP", quality=78)
    box = tuple(round(v * k) for v in (190, 585, 405, 1240))
    poly = [(205, 598), (255, 628), (355, 652), (372, 740), (392, 880), (392, 1000), (360, 1090), (334, 1150), (328, 1232), (240, 1222), (206, 1215)]
    crop = res.crop(box).convert("RGBA")
    m = Image.new("L", crop.size, 0)
    ImageDraw.Draw(m).polygon([(x * k - box[0], y * k - box[1]) for x, y in poly], fill=255)
    crop.putalpha(m.filter(ImageFilter.GaussianBlur(3 * k)))
    s = 1100 / W * 2 * 0.92
    crop.resize((round(crop.width * s), round(crop.height * s)), Image.LANCZOS).save(os.path.join(out_dir, "flag-a.webp"), "WEBP", quality=85)
