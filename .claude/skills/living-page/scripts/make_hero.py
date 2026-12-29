#!/usr/bin/env python3
"""Get a hero picture ready to be brought to life. Needs: pip install pillow numpy

  python make_hero.py asleep.png --awake awake.png --out site/img
  python make_hero.py plant.jpg --cut --out site/img          (cut out a plain background)
  python make_hero.py hero.png --look                          (only report, write nothing)

What it does
  - fades the outer edge, so a cut-out with a shadow never shows a hard border on a coloured page
  - saves light webp files, one for desktop and one for phones
  - with --awake, finds exactly where the two pictures differ, tells you if they are not aligned, and writes the eyes for you
  - writes rig.json, a first rig with breathing already set. Open assets/tools/photo-rigger.html to finish it by eye."""
import argparse, json, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageOps

def load(p):
    im = ImageOps.exif_transpose(Image.open(p)); had = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
    return im.convert("RGBA"), had

def cut(im, tol):
    """soft cut-out of a plain background, growing in from the border. For hair, fur or busy backgrounds use a real cut-out tool."""
    a = np.asarray(im.convert("RGB")).astype(np.int16); h, w = a.shape[:2]; edge = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]); bg = np.median(edge, 0)
    d = np.abs(a - bg).max(2); spread = np.percentile(np.abs(edge - bg).max(1), 90)
    if spread > 40: print(f"! The border is not plain (varies by {spread:.0f}). This simple cut-out will look rough. Use a proper tool for this one.")
    k = 4; s = d[::k, ::k] < tol; seen = np.zeros_like(s); seen[0], seen[-1], seen[:, 0], seen[:, -1] = s[0], s[-1], s[:, 0], s[:, -1]
    for _ in range(4000):
        g = seen.copy(); g[1:] |= seen[:-1]; g[:-1] |= seen[1:]; g[:, 1:] |= seen[:, :-1]; g[:, :-1] |= seen[:, 1:]; g &= s
        if (g == seen).all(): break
        seen = g
    out = np.asarray(Image.fromarray((seen * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)) / 255.0; al = np.clip(1 - out * np.clip(1.6 - d / tol, 0, 1), 0, 1)
    r = im.copy(); r.putalpha(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))); return r

def fade(im, f):
    a = np.asarray(im).copy(); h, w = a.shape[:2]; n = max(2, int(min(w, h) * f)); r = lambda L: np.clip(np.minimum(np.arange(L), np.arange(L)[::-1]) / n, 0, 1); s = lambda t: t * t * (3 - 2 * t); e = np.concatenate([a[0, :, 3], a[-1, :, 3], a[:, 0, 3], a[:, -1, 3]]); b = float(np.percentile(e, 60)); b = b if b < 40 else 0
    a[..., 3] = (np.clip((a[..., 3].astype(float) - b) / (255 - b), 0, 1) * 255 * s(r(w))[None] * s(r(h))[:, None]).astype(np.uint8); return Image.fromarray(a)

def blobs(m):
    h, w = m.shape; lab = np.zeros(m.shape, int); out = []
    for y, x in zip(*np.nonzero(m)):
        if lab[y, x]: continue
        st, n = [(y, x)], len(out) + 1; lab[y, x] = n; pts = []
        while st:
            a, b = st.pop(); pts.append((a, b))
            for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if 0 <= c < h and 0 <= d < w and m[c, d] and not lab[c, d]: lab[c, d] = n; st.append((c, d))
        out.append(np.array(pts))
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("still"); p.add_argument("--awake"); p.add_argument("--out", default="img"); p.add_argument("--name"); p.add_argument("--cut", action="store_true"); p.add_argument("--tolerance", type=float, default=26)
    p.add_argument("--fade", type=float, default=.05, help="how much of the edge to fade, 0 for a full-bleed picture"); p.add_argument("--width", type=int, default=2000); p.add_argument("--phone", type=int, default=1200); p.add_argument("--quality", type=int, default=86); p.add_argument("--look", action="store_true"); o = p.parse_args()
    im, had = load(o.still); im = cut(im, o.tolerance) if o.cut else im; W, H = im.size; print(f"{W} x {H}, {'see-through' if had or o.cut else 'solid background'}")
    if W < 1600: print("! Under 1600 pixels wide. It will look soft when it fills a desktop screen.")
    al = np.asarray(im)[..., 3]; solid = al.min() == 255; border = max(al[0].max(), al[-1].max(), al[:, 0].max(), al[:, -1].max())
    if not solid and border > 8 and o.fade == 0: print("! Something touches the border. Without a fade it will show as a straight cut.")
    do = o.fade > 0 and not solid and border > 8; im2 = fade(im, o.fade) if do else im; k = min(1, o.width / W); w, h = round(W * k), round(H * k); name = o.name or os.path.splitext(os.path.basename(o.still))[0]; rig = {"size": [w, h], "parts": [], "wake": {}}
    ys, xs = np.nonzero(al > 128); x0, x1, y0, y1 = [v * k for v in (xs.min(), xs.max(), ys.min(), ys.max())] if len(xs) else (0, w, 0, h); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rig["parts"].append({"name": "body", "does": "breathe", "at": [round(cx), round(cy)], "reach": [round((x1 - x0) * .55), round((y1 - y0) * .6)], "pivot": [round(cx), round(y1)], "amount": .025, "every": 4.4, "soft": .35}); files = {name: im2}
    if o.awake:
        aw, _ = load(o.awake)
        if aw.size != (W, H): sys.exit(f"The awake picture is {aw.size[0]} x {aw.size[1]}. Both must be the same size and framing.")
        A, B = [np.asarray(q.convert("RGB").resize((W // 4, H // 4), Image.BILINEAR)).astype(np.int16) for q in (im, aw)]; vis = np.asarray(im.resize((W // 4, H // 4), Image.BILINEAR))[..., 3] > 128; d = np.abs(A - B).max(2) * vis; m = d > 34; share = m.sum() / max(1, vis.sum())
        if share > .12: print(f"! {share:.0%} of the subject changed between the two pictures. They are not the same shot, so the change will look like a jump. Only the eyes (or the one thing that wakes) may differ.")
        bl = sorted([b for b in blobs(m) if len(b) > 14], key=len, reverse=True)[:2]; eyes = []
        for b in bl:
            by, bx = b[:, 0] * 4 * k, b[:, 1] * 4 * k; ex, ey, ew, eh = (bx.min() + bx.max()) / 2, (by.min() + by.max()) / 2, bx.max() - bx.min(), by.max() - by.min(); ew = max(ew, eh * .95); eyes.append((ex, ey, ew, eh))
        for i, (ex, ey, ew, eh) in enumerate(sorted(eyes)):
            r = float(np.clip(eh / max(1, ew), .35, 1.05)); rig["parts"].append({"name": f"eye{i+1}", "does": "eye", "from": [round(ex - ew * .54), round(ey)], "to": [round(ex + ew * .54), round(ey)], "up": round(r, 2), "down": round(r, 2), "round": 1 if r > .75 else .4, "gaze": .06, "first": i == len(eyes) - 1}); print(f"  eye {i+1}: middle {ex:.0f},{ey:.0f}, {ew:.0f} wide, {eh:.0f} high")
        if eyes: mx, my = np.mean([e[0] for e in eyes]), np.mean([e[1] for e in eyes]); rig["wake"] = {"at": [round(mx), round(my)], "near": round(w * .14), "hold": 2.6, "peek": [8, 15]}
        else: print("! The two pictures look the same. Nothing would wake.")
        files[name + "-awake"] = fade(aw, o.fade) if do else aw; rig["awake"] = f"img/{name}-awake.webp"
    if o.look: print(json.dumps(rig, indent=1)); return
    os.makedirs(o.out, exist_ok=True)
    for n, q in files.items():
        for sfx, tw in (("", w), ("-phone", min(w, o.phone))):
            f = os.path.join(o.out, n + sfx + ".webp"); q.resize((tw, round(H * tw / W)), Image.LANCZOS).save(f, quality=o.quality, method=6); print(f"  {f}  {os.path.getsize(f) // 1024} KB")
    json.dump(rig, open(os.path.join(o.out, "rig.json"), "w"), indent=1); print(f"  {os.path.join(o.out, 'rig.json')}  a first rig. Tune it in photo-rigger.html")
main()
