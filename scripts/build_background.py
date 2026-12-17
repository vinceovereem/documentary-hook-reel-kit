#!/usr/bin/env python3
"""Render the clay documentary background video from <project>/timeline.json.

  python scripts/build_background.py <project>

Writes <build>/bg.mp4 (1080x1920, 30 fps, no audio).

timeline.json:
  "duration": 27.6,
  "step_fps": 30,                               # 30 = keep the clip's own motion (clay look, as in the pigeon reel)
                                                # 12 = step clips to 12 fps (chunkier stop-motion)
  "images": {"empty_desk": "img/empty_desk.png", ...},   # stills and plates (PNG/JPG)
  "clips":  {"c1": "vid/c1.mp4", ...},           # image-to-video clips
  "segments": [ {"start": 0, "end": 5.0, "type": "clip", "src": "c1", "offset": 0}, ... ],
  "remove_subject": {                           # optional: take the hook subject out of the product part
      "start": 16.0, "fade": 0.12,              #   fade begins here, done after "fade" seconds
      "plate": "img/empty_desk.png",            #   the same shot without the subject (subject + shadow removed)
      "mask": "img/mask_subject.png"            #   optional white = replace; omit to crossfade the whole frame
  }

Segment types
  clip       play a clip. "offset" is where in the clip to start (seconds). When the clip runs out,
             its last frame is held; add "zoom": [from, to] for a smooth push-in on the held frame.
  hold       hold one frame of a clip ("at": seconds into the clip) with an optional push-in.
  still      a still image with a smooth slow push-in ("zoom": [from, to]). No jitter.
  endcard    plain cream (#F6F5F1). The end card itself is an overlay.
Rules baked in: every frame covers the whole 1080x1920 frame (cover scaling at >= 1.0x), and stills
only ever move with a smooth push-in, never shake.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import FPS, H, W, build_dir, load_json, load_project, project_dir, rel  # noqa: E402


def probe_fps(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=avg_frame_rate", "-of", "default=nw=1:nk=1", str(path)],
                         capture_output=True, text=True, check=True).stdout.strip()
    try:
        n, d = out.split("/")
        return float(n) / float(d) if float(d) else 30.0
    except ValueError:
        return 30.0


def main():
    pdir = project_dir()
    proj = load_project(pdir)
    tl = proj.get("timeline") or load_json(pdir / "timeline.json")
    bdir = build_dir(pdir, proj)
    dur = float(tl.get("duration", proj.get("duration")))
    step = float(tl.get("step_fps", 30))

    IM = {n: Image.open(rel(pdir, p)).convert("RGB") for n, p in tl.get("images", {}).items()}
    V, VFPS = {}, {}
    for n, p in tl.get("clips", {}).items():
        src = rel(pdir, p)
        if not src.exists():
            sys.exit(f"clip not found: {p}")
        d = bdir / "clip_frames" / n
        d.mkdir(parents=True, exist_ok=True)
        for old in d.glob("*.png"):
            old.unlink()
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"fps={FPS},scale=1080:-2",
                        str(d / "%04d.png")], check=True)
        V[n] = sorted(d.glob("*.png"))
        VFPS[n] = FPS
        if not V[n]:
            sys.exit(f"clip has no frames: {p}")
    cache = {}

    def load(p):
        if p not in cache:
            if len(cache) > 60:
                cache.clear()
            cache[p] = Image.open(p).convert("RGB")
        return cache[p]

    def clip_frame(n, tt):
        fs = V[n]
        q = max(tt, 0)
        if step < FPS:
            q = int(q * step) / step
        return load(fs[min(len(fs) - 1, int(round(q * FPS)))])

    def place(src, zoom=1.0, ax=0.5, ay=0.5):
        sw, sh = src.size
        s = max(W / sw, H / sh) * max(1.0, zoom)
        ox, oy = (W - sw * s) * ax, (H - sh * s) * ay
        if abs(s - 1) < 1e-6 and src.size == (W, H):
            return src
        return src.transform((W, H), Image.AFFINE, (1 / s, 0, -ox / s, 0, 1 / s, -oy / s),
                             resample=Image.BICUBIC)

    def lin(t, a, b):
        return min(1, max(0, (t - a) / (b - a))) if b > a else 1.0

    def zoom_at(seg, t):
        z = seg.get("zoom", 1.0)
        if isinstance(z, (int, float)):
            return float(z)
        return z[0] + (z[1] - z[0]) * lin(t, seg["start"], seg["end"])

    cream = Image.new("RGB", (W, H), (246, 245, 241))

    def make(seg):
        a, b = seg["start"], seg["end"]
        ax, ay = seg.get("anchor", [0.5, 0.5])
        kind = seg["type"]
        if kind == "clip":
            n, off = seg["src"], seg.get("offset", 0)
            clip_len = len(V[n]) / FPS
            usable = seg.get("use_until", clip_len)

            def fn(t):
                tt = off + (t - a)
                if tt < usable:
                    return place(clip_frame(n, tt), zoom_at(seg, t), ax, ay)
                held = clip_frame(n, seg["hold_at"]) if "hold_at" in seg else clip_frame(n, usable - 1 / FPS)
                return place(held, zoom_at(seg, t), ax, ay)
            return fn
        if kind == "hold":
            im = clip_frame(seg["src"], seg.get("at", 0))
            return lambda t: place(im, zoom_at(seg, t), ax, ay)
        if kind == "still":
            im = IM[seg["src"]]
            return lambda t: place(im, zoom_at(seg, t), ax, ay)
        if kind == "endcard":
            return lambda t: cream
        sys.exit(f"unknown segment type {kind}")

    segs = [(s["start"], s["end"], make(s)) for s in tl["segments"]]

    RS = tl.get("remove_subject")
    plate = mask = None
    if RS:
        plate = place(Image.open(rel(pdir, RS["plate"])).convert("RGB"))
        if RS.get("mask"):
            mask = place(Image.open(rel(pdir, RS["mask"])).convert("L"))

    def remove(im, t):
        if not RS or t < RS["start"]:
            return im
        a = lin(t, RS["start"], RS["start"] + RS.get("fade", 0.12))
        if mask is not None:
            m = mask if a >= 1 else mask.point(lambda v: int(v * a))
            return Image.composite(plate, im, m)
        return Image.blend(im, plate, a)

    out = bdir / "bg.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                          f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "12", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    N = round(dur * FPS)
    for f in range(N):
        t = f / FPS
        im = None
        for s0, s1, fn in segs:
            if s0 <= t < s1:
                im = fn(t)
                break
        if im is None:
            im = segs[-1][2](min(t, segs[-1][1] - 1 / FPS))
        im = remove(im.convert("RGB"), t)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    print("background written:", out, N, "frames")


if __name__ == "__main__":
    main()
