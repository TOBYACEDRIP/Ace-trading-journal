#!/usr/bin/env python3
"""Film the page being scrolled, smoothly, even on a slow machine. For sharing a preview.
  python film_page.py http://localhost:8000/ film.mp4 --seconds 40 --size 1440x900
  --path "0:0 6:1.8 9:1.8 40:end"   times in seconds : place in screens. The default is one even scroll.
Needs playwright, a Chrome and ffmpeg. It steps the page's own clock, so every frame is exact."""
import argparse, os, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("url"); a.add_argument("out"); a.add_argument("--seconds", type=float, default=40); a.add_argument("--fps", type=int, default=30); a.add_argument("--size", default="1440x900"); a.add_argument("--path"); a.add_argument("--chrome"); o = a.parse_args(); w, h = map(int, o.size.split("x"))
chrome = o.chrome or next((c for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome") if os.path.exists(c)), None); d = tempfile.mkdtemp()
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=chrome, args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); p = b.new_page(viewport={"width": w, "height": h}); p.goto(o.url, wait_until="load"); p.wait_for_timeout(2000)
    p.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(e=>e.__livingPage);window.__pg=e.__livingPage;window.__pg.pause()}"); end = p.evaluate("(document.documentElement.scrollHeight-innerHeight)/innerHeight")
    keys = [(float(t), end if y == "end" else float(y)) for t, y in (k.split(":") for k in o.path.split())] if o.path else [(0, 0), (1.5, 0), (o.seconds - 1.5, end), (o.seconds, end)]; N = int(keys[-1][0] * o.fps); css = p.context.new_cdp_session(p)
    for i in range(N):
        t = i / o.fps; k = max(j for j in range(len(keys)) if keys[j][0] <= t); (t0, y0), (t1, y1) = keys[k], keys[min(k + 1, len(keys) - 1)]; u = 0 if t1 == t0 else (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u) if o.path else u
        p.evaluate("([y,d])=>{scrollTo({top:y*innerHeight,behavior:'instant'});window.__pg.step(d);document.getAnimations().forEach(a=>{if(a.playState==='running'){a.pause()}if(a.currentTime!=null)a.currentTime=Number(a.currentTime)+d*1000})}", [y0 + (y1 - y0) * u, 1 / o.fps]); p.screenshot(path=f"{d}/{i:05d}.jpg", type="jpeg", quality=88)
        if i % 150 == 0: print(f"{i}/{N}", flush=True)
    b.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(o.fps), "-i", f"{d}/%05d.jpg", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", o.out], check=True); shutil.rmtree(d); print(o.out)
