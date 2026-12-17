#!/usr/bin/env python3
"""Local checks for the bring-your-own path and --dry-run. No API key, no network.

  python scripts/test_byo.py

Uses the pigeon prompts for dry-run checks, then builds a whole short reel from placeholder
files made with ffmpeg (coloured clay-like backgrounds, a tone as the voice, even word timings,
manual words). Fails if requests.get/post is called.
"""
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
EXAMPLE = ROOT / "examples" / "pigeon"
sys.path.insert(0, str(SCRIPTS))

os.environ.pop("ELEVENLABS_API_KEY", None)
os.environ.pop("OPENAI_API_KEY", None)
for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY"):
    os.environ[k] = "http://127.0.0.1:9"

import requests  # noqa: E402

CALLS = []


def _boom(*args, **kwargs):
    CALLS.append(args[:2])
    raise AssertionError(f"network call: {args[:2]}")


requests.get = _boom
requests.post = _boom
requests.Session.request = _boom

import generate  # noqa: E402
from align_words import even_words, load_words_file  # noqa: E402


def run_main(argv):
    buf = io.StringIO()
    old_argv, old_out = sys.argv, sys.stdout
    sys.argv = argv
    sys.stdout = buf
    code = 0
    try:
        try:
            generate.main()
        except SystemExit as e:
            code = 0 if e.code in (None, 0) else (e.code if isinstance(e.code, int) else 1)
    finally:
        sys.argv, sys.stdout = old_argv, old_out
    return code, buf.getvalue()


def expect(cond, msg):
    if not cond:
        raise SystemExit(msg)


def sh(*cmd):
    subprocess.run([str(c) for c in cmd], check=True, env=os.environ.copy())


def main():
    example = str(EXAMPLE / "project")
    for provider in ("elevenlabs", "openai", "manual"):
        for cmd in ("images", "videos", "tts"):
            code, out = run_main(["generate.py", example, cmd, "--dry-run", "--provider", provider])
            expect(code == 0, f"dry-run {provider} {cmd} exited {code}\n{out}")
            expect(CALLS == [], f"dry-run {provider} {cmd} called the network: {CALLS}")
    _, el_out = run_main(["generate.py", example, "images", "--dry-run", "--provider", "elevenlabs"])
    expect("would generate" in el_out, "elevenlabs dry-run lost its plan line")
    _, vid_out = run_main(["generate.py", example, "videos", "--dry-run"])
    expect("would animate" in vid_out, "elevenlabs video dry-run lost its plan line")
    _, tts_out = run_main(["generate.py", example, "tts", "--dry-run"])
    expect("would speak with" in tts_out and "Vee-cents" in tts_out, "elevenlabs tts dry-run lost the script")
    _, oai = run_main(["generate.py", example, "images", "--dry-run", "--provider", "openai"])
    expect("gpt-image-2.6-sunburst" in oai and "1024x1536" in oai, f"openai plan missing model:\n{oai}")
    _, oai_vid = run_main(["generate.py", example, "videos", "--dry-run", "--provider", "openai"])
    expect("would not call openai for video" in oai_vid, oai_vid)
    code, oai_real_vid = run_main(["generate.py", example, "videos", "--provider", "openai"])
    expect(code != 0 and "would not call openai for video" in oai_real_vid and CALLS == [], oai_real_vid)
    code, manual = run_main(["generate.py", example, "images", "--provider", "manual"])
    expect(code == 1 and "MISSING" in manual, f"manual images should report missing files, got {code}\n{manual}")
    code, _ = run_main(["generate.py", example, "images", "--provider", "openai"])
    expect(code != 0 and CALLS == [], "openai without a key tried the network or exited 0")
    code, voices = run_main(["generate.py", example, "voices", "--provider", "openai"])
    expect(code == 0 and "onyx" in voices and CALLS == [], voices)

    words = even_words("A homing pigeon", 2.0)
    expect([w["w"] for w in words] == ["A", "homing", "pigeon"], words)
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "words.txt"
        p.write_text("0.10 0.40 A\n0.40 0.70 homing\n", encoding="utf-8")
        loaded = load_words_file(p)
        expect(loaded[0] == {"w": "A", "s": 0.1, "e": 0.4}, loaded)

        # ---- full local build from placeholder files
        proj = Path(td) / "reel"
        for d in ("img", "vid", "vo"):
            (proj / d).mkdir(parents=True)
        for f in EXAMPLE.glob("project/*.json"):
            shutil.copy(f, proj / f.name)
        still = EXAMPLE / "cover-pigeon-clay.jpg"
        for name in ("s1", "empty_desk"):
            shutil.copy(still, proj / "img" / f"{name}.jpg")
        # mask: white lower-middle block
        from PIL import Image, ImageDraw
        m = Image.new("L", (1080, 1920), 0)
        ImageDraw.Draw(m).rectangle([250, 900, 800, 1700], fill=255)
        m.save(proj / "img" / "mask_subject.png")
        cut = Image.new("RGBA", (400, 480), (0, 0, 0, 0))
        ImageDraw.Draw(cut).ellipse([40, 40, 360, 440], fill=(150, 150, 160, 255))
        cut.save(proj / "img" / "subject_cutout.png")
        sh(sys.executable, SCRIPTS / "make_receipt.py", proj / "img" / "receipt-dan.png",
           json.dumps({"amount": "£180.00", "date": "16 Dec 2026 · 18:12", "note": "Garden fence repair",
                       "fromname": "Dan Cooper", "fromdet": "+447700900123", "initfrom": "DC",
                       "toname": "Tom Riley Carpentry", "initto": "TR", "ref": "3a9e77c1"}))
        for i, col in enumerate(("0x8FB58A", "0xA9C6E8", "0xD9C7A3", "0xB7C9A0", "0xC8B28A", "0xE3D7BE"), 1):
            sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c={col}:s=1080x1920:d=5",
               "-vf", "drawbox=x='mod(t*120,900)':y=800:w=160:h=160:color=0x555555:t=fill",
               "-r", "24", "-pix_fmt", "yuv420p", proj / "vid" / f"c{i}.mp4")
        tl = json.loads((proj / "timeline.json").read_text())
        tl["images"]["empty_desk"] = "img/empty_desk.jpg"
        tl["remove_subject"]["plate"] = "img/empty_desk.jpg"
        (proj / "timeline.json").write_text(json.dumps(tl))
        # voice: a tone, treated as speech-free placeholder
        sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=220:duration=26",
           "-ar", "48000", "-ac", "1", proj / "vo" / "take.wav")
        sh(sys.executable, SCRIPTS / "prepare_vo.py", proj, "vo/take.wav", "--name", "vo", "--no-align")
        wav = proj / "build" / "vo" / "vo.wav"
        words_out = proj / "build" / "vo" / "vo_words.json"
        expect(wav.exists() and not words_out.exists(), "prepare_vo --no-align should not write words")
        script = ("A homing pigeon can be released hundreds of miles from home and still find its way back. "
                  "It reads the position of the sun. Scientists still argue about how. One of the main reasons "
                  "is that with Vcents you can send payment links on WhatsApp and keep track of who has paid.")
        sh(sys.executable, SCRIPTS / "align_words.py", wav, words_out, "--even-text", script)
        ov = json.loads((proj / "overlays.json").read_text())
        ov["vo_words"] = "build/vo/vo_words.json"
        ov["mix"]["vo"] = "build/vo/vo.wav"
        (proj / "overlays.json").write_text(json.dumps(ov))
        checked = subprocess.run([sys.executable, str(SCRIPTS / "check_assets.py"), str(proj)],
                                 capture_output=True, text=True, env=os.environ.copy())
        expect(checked.returncode == 0, checked.stdout + checked.stderr)
        code, listing = run_main(["generate.py", str(proj), "videos", "--provider", "manual"])
        expect(code == 0 and CALLS == [], listing)

        for s in ("build_background.py", "build_overlay.py", "render_overlay.py", "mix_audio.py"):
            sh(sys.executable, SCRIPTS / s, proj)
        sh(sys.executable, SCRIPTS / "assemble.py", proj, "--version", "test")
        sh(sys.executable, SCRIPTS / "make_cover.py", proj)
        reel = proj / "out" / "reel-byo-test-test.mp4"
        if not reel.exists():
            reel = next((proj / "out").glob("reel-*test.mp4"))
        info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                          "stream=codec_type,width,height,r_frame_rate:format=duration",
                                          "-of", "json", str(reel)], capture_output=True, text=True, check=True).stdout)
        v = next(s for s in info["streams"] if s["codec_type"] == "video")
        expect((v["width"], v["height"], v["r_frame_rate"]) == (1080, 1920, "30/1"), info)
        expect(any(s["codec_type"] == "audio" for s in info["streams"]), "no audio")
        expect(abs(float(info["format"]["duration"]) - 27.6) < 0.1, info["format"])
        expect((proj / "out" / "cover-byo-test.png").exists() or list((proj / "out").glob("cover-*.png")), "no cover")
        print("built", reel.name, info["format"]["duration"], "s")

    expect(CALLS == [], f"unexpected network calls: {CALLS}")
    print("byo tests passed")


if __name__ == "__main__":
    main()
