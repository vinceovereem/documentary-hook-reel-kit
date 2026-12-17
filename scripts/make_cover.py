#!/usr/bin/env python3
"""Render the cover / thumbnail PNG (1080x1920) for a documentary-hook reel.

  python scripts/make_cover.py <project>

project.json "cover":
  {"background": "build/bg.mp4" | "img/s1.png",   # a video takes the frame at "at" seconds
   "at": 1.0,
   "badge": "A short documentary",
   "title": "How a pigeon <b>never</b> gets lost"}  # <b>...</b> is drawn in emerald
Writes <out>/cover-<name>.png. Keep the title in the centre of the frame: Instagram crops covers
to a 3:4 or 1:1 tile in the profile grid.
"""
import html
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import build_dir, find_chrome, load_project, out_dir, project_dir, rel, stage_assets  # noqa: E402

pdir = project_dir()
proj = load_project(pdir)
bdir = build_dir(pdir, proj)
stage_assets(bdir)
C = proj["cover"]
bg = rel(pdir, C.get("background", "build/bg.mp4"))
if bg.suffix.lower() in (".mp4", ".mov", ".webm"):
    frame = bdir / "cover_bg.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(C.get("at", 1.0)), "-i", str(bg),
                    "-frames:v", "1", str(frame)], check=True)
    bg = frame
img = os.path.relpath(bg, bdir)
title = html.escape(C["title"]).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
badge = html.escape(C.get("badge", "A short documentary"))
doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Bakbak;src:url(assets/brand/bakbak-one.woff2) format('woff2')}}
@font-face{{font-family:JBM;src:url(assets/brand/jetbrains-mono.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url({img}) center/cover}}
.ct{{position:absolute;left:60px;right:60px;top:330px;text-align:center;font-family:Bakbak;font-size:112px;line-height:1.02;text-transform:uppercase;color:#fff;-webkit-text-stroke:16px #1E3A32;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.35)}}
.ct b{{color:#10B981;font-weight:400}}
.lt{{position:absolute;left:0;right:0;top:220px;display:flex;justify-content:center}}
.lt div{{font-family:JBM;font-weight:700;font-size:30px;letter-spacing:.14em;color:#F6F5F1;background:rgba(30,58,50,.92);padding:14px 24px;border-radius:14px;text-transform:uppercase}}
</style></head><body><div class="bg"></div><div class="ct">{title}</div><div class="lt"><div>{badge}</div></div></body></html>"""
(bdir / "cover.html").write_text(doc, encoding="utf-8")
out = out_dir(pdir, proj) / f"cover-{proj.get('name', 'reel')}.png"
from playwright.sync_api import sync_playwright  # noqa: E402
with sync_playwright() as p:
    exe = find_chrome()
    b = p.chromium.launch(**({"executable_path": exe} if exe else {}), args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((bdir / "cover.html").resolve().as_uri(), wait_until="networkidle")
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=str(out))
    b.close()
print("cover written:", out)
