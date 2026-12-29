#!/usr/bin/env python3
"""Put a whole page into one html file that opens with a double click and can be sent to anyone.
  python bundle.py site/index.html page.html
Styles, scripts, fonts, pictures and the files named inside rigs and card settings all go in. Big videos stay outside (it says so)."""
import base64, mimetypes, os, re, sys
if len(sys.argv) < 3: sys.exit(__doc__)
src, out = sys.argv[1:3]; root = os.path.dirname(os.path.abspath(src)); LIMIT = 6_000_000; left = []; mimetypes.add_type("font/woff2", ".woff2"); mimetypes.add_type("image/webp", ".webp"); mimetypes.add_type("model/gltf-binary", ".glb")
def path(u, base=root): return None if re.match(r"(https?:|data:|blob:|#|mailto:|//)", u) or not u else os.path.join(base, u.split("?")[0].split("#")[0])
seen = {}
def data(u, base=root):
    p = path(u, base)
    if not p or not os.path.isfile(p): return u
    if os.path.getsize(p) > LIMIT: left.append(u); return u
    if p not in seen: seen[p] = f"data:{mimetypes.guess_type(p)[0] or 'application/octet-stream'};base64," + base64.b64encode(open(p, "rb").read()).decode()
    return seen[p]
s = open(src, encoding="utf-8").read()
def css(m):
    h = re.search(r'href="([^"]+)"', m[0])[1]; p = path(h)
    if not p or not os.path.isfile(p): return m[0]
    t = open(p, encoding="utf-8").read(); b = os.path.dirname(p); return "<style>" + re.sub(r"url\(['\"]?([^'\")]+)['\"]?\)", lambda q: f"url({data(q[1], b)})", t) + "</style>"
def js(m):
    p = path(m[2])
    if not p or not os.path.isfile(p): return m[0]
    return f"<script{(m[1] + m[3]).rstrip()}>" + open(p, encoding="utf-8").read().replace("</script", "<\\/script") + "</script>"
s = re.sub(r"<link[^>]+rel=\"preload\"[^>]*>\s*", "", s); s = re.sub(r'<link[^>]+rel="stylesheet"[^>]*>', css, s)
s = re.sub(r'(<(?:img|source|video|link)\b[^>]*?\b(?:src|href|poster)=")([^"]+)(")', lambda m: m[1] + data(m[2]) + m[3], s)
s = re.sub(r'(srcset=")([^"]+)(")', lambda m: m[1] + ", ".join(" ".join([data(q.split()[0])] + q.split()[1:]) for q in m[2].split(", ")) + m[3], s)
s = re.sub(r'("(?:[\w./ -]+\.(?:webp|png|jpe?g|avif|glb|svg|mp4|json))")', lambda m: '"' + data(m[1][1:-1]) + '"', s)
s = re.sub(r'<script([^>]*?)\ssrc="([^"]+)"([^>]*)></script>', js, s)
open(out, "w", encoding="utf-8").write(s); print(f"{out}  {os.path.getsize(out) / 1e6:.1f} MB"); [print("  left outside, too big:", u) for u in left]
