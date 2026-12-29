#!/usr/bin/env python3
"""Look at the whole page the way a visitor does, on a desktop, on a phone and with motion turned off.
  python check_page.py site/index.html --out check
Needs: pip install playwright pillow, and a Chrome (playwright install chromium, or --chrome /path/to/chrome).
Writes one contact sheet per view and prints what is broken. LOOK AT THE SHEETS. A script cannot tell you if a page is beautiful."""
import argparse, functools, glob, http.server, os, shutil, sys, threading
from playwright.sync_api import sync_playwright
from PIL import Image, ImageStat
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("page"); a.add_argument("--out", default="check"); a.add_argument("--every", type=float, default=.8, help="screens between pictures"); a.add_argument("--only", help="desktop, phone or calm"); a.add_argument("--chrome"); o = a.parse_args(); os.makedirs(o.out, exist_ok=True)
if o.page.startswith("http"): url = o.page
else:
    p = os.path.abspath(o.page); root = os.path.dirname(p)
    while "../" in open(p, encoding="utf-8", errors="ignore").read(200000) and root.count(os.sep) > os.path.dirname(p).count(os.sep) - 3: root = os.path.dirname(root)
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *x): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=root)); threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f"http://127.0.0.1:{srv.server_port}/{os.path.relpath(p, root)}"
chrome = o.chrome or next((c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome") if os.path.exists(c)), None)
AUDIT = """()=>{const out=[],vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>1&&r.height>1&&c.visibility!=='hidden'&&c.display!=='none'},q=s=>[...document.querySelectorAll(s)],nm=e=>(e.id?'#'+e.id:e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:e.tagName.toLowerCase());
if(document.documentElement.scrollWidth>innerWidth+1)out.push('Page is wider than the screen by '+(document.documentElement.scrollWidth-innerWidth)+'px');
const h=q('h1').length;if(h!==1)out.push('There should be one h1, found '+h);if(!document.title)out.push('No page title');if(!q('meta[name=description]').length)out.push('No description for search and sharing');if(!document.documentElement.lang)out.push('No lang on <html>');
q('img').forEach(e=>{if(!e.hasAttribute('alt'))out.push('Picture without alt: '+(e.getAttribute('src')||'').slice(0,50));if(e.complete&&!e.naturalWidth)out.push('Picture did not load: '+(e.getAttribute('src')||'').slice(0,60))});
q('button,a[href],input,select,textarea').forEach(e=>{const n=(e.textContent||'').trim()||e.getAttribute('aria-label')||e.title||(e.labels&&e.labels[0]&&e.labels[0].textContent)||(e.querySelector('img')&&e.querySelector('img').alt);if(!n)out.push('No name for screen readers: '+nm(e));const r=e.getBoundingClientRect();if(vis(e)&&innerWidth<700&&!e.closest('[data-ui],p')&&(r.height<40||r.width<40))out.push('Small to tap ('+Math.round(r.width)+'x'+Math.round(r.height)+'): '+n.slice(0,30))});
const small=new Set();q('p,li,span,a,button,label,small').forEach(e=>{if(e.closest('[data-ui],[aria-hidden=true]'))return;if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<13)small.add(e.textContent.trim().slice(0,30))});if(small.size)out.push('Text under 13px: '+[...small].slice(0,5).join(' | '));
q('a[href^="#"]').forEach(e=>{const t=e.getAttribute('href').slice(1);if(t&&!document.getElementById(t))out.push('Link goes nowhere: #'+t)});return [...new Set(out)]}"""
bad = 0
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=chrome, args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    for name, w, h, calm in (("desktop", 1440, 900, 0), ("phone", 390, 844, 0), ("calm", 1440, 900, 1)):
        if o.only and o.only != name: continue
        c = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce" if calm else "no-preference", has_touch=w < 700, is_mobile=w < 700); p = c.new_page(); log, size = [], [0]
        p.on("console", lambda m: log.append(m.text[:200]) if m.type in ("error", "warning") and "GPU stall" not in m.text and "GL Driver" not in m.text and "Failed to load resource" not in m.text else None); p.on("pageerror", lambda e: log.append("error: " + str(e)[:200])); p.on("response", lambda r: (size.__setitem__(0, size[0] + int(r.headers.get("content-length") or 0)), log.append(f"not found ({r.status}): " + r.url[-80:]) if r.status >= 400 and "favicon" not in r.url else None))
        p.goto(url, wait_until="load"); p.wait_for_timeout(1500); first = size[0]; live = p.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(e=>e.__livingPage);window.__pg=e&&e.__livingPage;window.__pg&&window.__pg.pause();return !!window.__pg}"); H_ = p.evaluate("document.documentElement.scrollHeight"); n, y, shots, blank = 0, 0, [], []
        for f in glob.glob(f"{o.out}/_{name}*.jpg"): os.remove(f)
        while True:
            p.evaluate("y=>scrollTo({top:y,behavior:'instant'})", y)
            for _ in range(3):
                if live: p.evaluate("()=>{for(let i=0;i<26;i++)window.__pg.step(1/30)}")
                p.wait_for_timeout(160)
            f = f"{o.out}/_{name}{n:03d}.jpg"; p.screenshot(path=f, type="jpeg", quality=80); shots.append(f)
            if max(ImageStat.Stat(Image.open(f).convert("L")).stddev) < 3: blank.append(round(y / h, 1))
            if y >= H_ - h: break
            y = min(H_ - h, y + h * o.every); n += 1
        issues = p.evaluate(AUDIT); issues += [f"Nearly empty screen at {x} screens down" for x in blank]; issues += sorted(set(log)); cols = 5 if w > 700 else 9; tw = 480 if w > 700 else 240; th = round(tw * h / w); sh = Image.new("RGB", (cols * tw, -(-len(shots) // cols) * th), "#888")
        for i, f in enumerate(shots): sh.paste(Image.open(f).resize((tw - 4, th - 4)), ((i % cols) * tw, (i // cols) * th))
        sh.save(f"{o.out}/{name}.jpg", quality=84); print(f"\n{name.upper()}  {w}x{h}, {H_ / h:.1f} screens long, {first / 1e6:.1f} MB before scrolling, {size[0] / 1e6:.1f} MB in all  ->  {o.out}/{name}.jpg"); [print("  -", x) for x in issues] or print("  nothing broken that a script can see"); bad += len(issues); c.close()
        for f in shots: os.remove(f)
    b.close()
print("\nNow open the sheets and look. Then use it with your own hand on a real phone."); sys.exit(1 if bad else 0)
