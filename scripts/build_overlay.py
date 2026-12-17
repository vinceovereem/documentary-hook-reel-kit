#!/usr/bin/env python3
"""Build the transparent overlay HTML for a documentary-hook reel: documentary label,
word-by-word captions, the Vcents WhatsApp phone, and the end card.

  python scripts/build_overlay.py <project>

Writes <build>/overlay.html and <build>/timing.json (event times used by mix_audio.py).

overlays.json (see examples/pigeon/project/overlays.json for a filled-in one):
  duration, end_card_start, vo_words (path), vo_offset (0.2),
  display_map: [[[heard, tokens], "Shown"], ...]   e.g. [[["vsense"], "Vcents"]]
  caption_max_words (3), caption_max_chars (18),
  captions: {"explainer_top": 1330, "bridge_top": 760, "product_top": 236,
             "bridge_start": <time the overhead/bridge shot starts>, "phone_in": <time the phone slides in>}
      Captions sit low-middle during the explainer, move up on the bridge shot, and sit above the
      phone during the product part. All three positions stay out of Instagram's UI zones
      (top ~250 px, bottom ~400 px) once the text height is counted; check the contact sheet.
  label: {text, sub, start, end}          documentary title chip, e.g. "The homing pigeon"
  chat: {start, clock, zoom, x, y, screen_height, rows: [...], presses: [{id, t}], typing: [a, b],
         receipt: path}
      row kinds: "out" (the tradesperson's message), "invoice" (invoice card with a "Send to <name>"
      button), "in" (Vcents reply), "receipt" (receipt image). Times are reel seconds.
  end_card: {headline, cta, url, character: path to a transparent PNG cut-out of the hook subject
             (optional, bottom-right corner), character_wobble: true}
  mix: {...}   (read by mix_audio.py)
Captions: bold uppercase, white with a forest stroke, the word being spoken in emerald.
"""
import html
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "kitlib"))
from common import build_dir, load_json, load_project, project_dir, rel, stage_assets  # noqa: E402

pdir = project_dir()
proj = load_project(pdir)
bdir = build_dir(pdir, proj)
stage_assets(bdir)
os.environ["PC_ASSET_BASE"] = "assets"
os.chdir(bdir)
from helpers import *  # noqa: E402,F401,F403  (vendored overlay kit)

O = load_json(pdir / "overlays.json")
D = float(O["duration"])
ENDT = float(O["end_card_start"])
OFF = float(O.get("vo_offset", 0.2))

words = load_json(rel(pdir, O["vo_words"]))
WD = [dict(text=w["w"] if "w" in w else w["text"], start=round((w["s"] if "s" in w else w["start"]) + OFF, 3),
           end=round((w["e"] if "e" in w else w["end"]) + OFF, 3)) for w in words]
dmap = [(tuple(src), disp) for src, disp in O.get("display_map", [])]
for base in [(("vsense",), "Vcents"), (("v", "sense"), "Vcents"), (("v", "-cents"), "Vcents"),
             (("vee", "cents"), "Vcents")]:
    if base[0] not in [d[0] for d in dmap]:
        dmap.append(base)
# captions stop before the end card: the end card carries the closing "Vcents on WhatsApp / Try it now for free"
CAP_UNTIL = float(O.get("captions_until", ENDT - 0.1))
chunks = caption_chunks([w for w in WD if w["start"] < CAP_UNTIL], dmap,
                        maxw=O.get("caption_max_words", 3), maxc=O.get("caption_max_chars", 18))

E = html.escape
C = O.get("chat", {})
CAP = O.get("captions", {})
PH_IN = float(CAP.get("phone_in", C.get("start", 16.3)))
BRIDGE = float(CAP.get("bridge_start", PH_IN - 2.0))
CAP_EXPL = int(CAP.get("explainer_top", 1330))
CAP_BRIDGE = int(CAP.get("bridge_top", 760))
CAP_PROD = int(CAP.get("product_top", 236))


def local(path):
    """Path relative to build/ for an <img src>."""
    return os.path.relpath(rel(pdir, path), bdir)


def invoice_row(r, clock):
    name = r["first_name"]
    bid = r.get("id", "invb")
    frm, to = tuple(r["from"]), tuple(r["to"])
    amt = r["amount"]
    cap = r.get("caption", f"🧾 Invoice for {E(name)}, {amt}<br>🔗 <b>Payment link included</b><br>"
                           f"{E(r.get('pronoun', 'They'))} pay{'s' if r.get('pronoun', 'They') in ('He', 'She') else ''} "
                           f"from {'his' if r.get('pronoun') == 'He' else 'her' if r.get('pronoun') == 'She' else 'their'} "
                           f"banking app, no card")
    inner = f'''<div class="doc"><div class="pv" style="padding-top:0"><div>{a4_invoice(no=r["no"], date=r["date"], due=r["due"], frm=frm, to=to, lines=((r["line"], "1", amt, amt),), total=amt)}</div></div>
<div class="rw">{doc_icon()}<div><div class="nm">{E(r["no"])}.pdf</div><div class="sz">1 page · PDF · Payment link included</div></div></div></div>
<div class="tx">{cap}{meta(clock)}</div>'''
    return msg_in_raw(inner, "", [("", f"Send to {name}")], style="width:282px", rid=bid)


def receipt_row(path, clock):
    img = ('<div style="position:relative;line-height:0"><img src="' + local(path) +
           '" style="width:304px;height:432px;border-radius:8px;display:block"><span style="position:absolute;'
           'right:7px;bottom:5px;font:500 11px Rob;color:#fff;line-height:1;text-shadow:0 0 4px rgba(0,0,0,.6),'
           '0 0 2px rgba(0,0,0,.7)">' + clock + '</span></div>')
    return msg_in_raw(img, "", style="width:auto;padding:3px")


CLOCK = C.get("clock", "18:12")
rows, sends, recvs = [], [], []
for r in C.get("rows", []):
    k = r["kind"]
    t = float(r["t"])
    tm = r.get("time", CLOCK)
    if k == "out":
        rows.append((msg_out(r["text"], tm), t)); sends.append(t)
    elif k == "in":
        rows.append((msg_in(r["text"], tm), t)); recvs.append(t)
    elif k == "invoice":
        rows.append((invoice_row(r, tm), t)); recvs.append(t)
    elif k == "receipt":
        rows.append((receipt_row(r.get("image", C.get("receipt")), tm), t)); recvs.append(t)
    else:
        sys.exit(f"unknown chat row kind {k}")
PRESSES = [[p["id"], float(p["t"]), float(p["t"]) + float(p.get("dur", 0.3))] for p in C.get("presses", [])]
TYPING = C.get("typing", [-1, -1])

parts = []
L = O.get("label")
if L:
    sub = f'<s>{E(L["sub"])}</s>' if L.get("sub") else ""
    parts.append(f'<div class="sc" data-in="{L.get("start", 0.15)}" data-out="{L["end"]}" data-k="rise" data-d="0.3">'
                 f'<div class="lt"><i></i>{E(L["text"])}{sub}</div></div>')
if rows:
    phone = phone2(rows, CLOCK, C.get("screen_height", 704), C.get("zoom", 1.85), C.get("x", 168),
                   C.get("y", 353), ())
    parts.append(f'<div class="sc" data-in="{C.get("start", PH_IN)}" data-out="{ENDT + 0.3}" data-k="up" data-d="0.5">{phone}</div>')

EC = O.get("end_card", {})
char = ""
if EC.get("character"):
    wob = " wob" if EC.get("character_wobble", True) else ""
    char = f'<img class="pg{wob}" src="{local(EC["character"])}">'
parts.append(f'''<div class="sc" data-in="{ENDT}" data-k="pop" data-d="0.22"><div class="endc">
<div class="lg"><img src="{LOGO}"><b>Vcents</b></div>
<div class="h">{E(EC.get("headline", "Vcents on WhatsApp."))}</div>
<div class="cta"><div>{E(EC.get("cta", "Try it now for free"))}</div></div>
<div class="url">{E(EC.get("url", "v-cents.com"))}</div>
{char}</div></div>''')

CSS = """
html,body,.frame{background:transparent!important}
.cap{top:1330px!important;left:40px!important;right:40px!important}
.cap .p{background:none!important;padding:0!important;font-family:Bakbak!important;font-weight:400!important;font-size:80px!important;line-height:1.05!important;text-transform:uppercase;color:#fff!important;letter-spacing:.005em;-webkit-text-stroke:12px #1E3A32;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.35);white-space:normal!important;text-align:center}
.cap .p span.on{color:#10B981!important}
.dev{box-shadow:0 30px 70px rgba(30,58,50,.40),0 6px 18px rgba(30,58,50,.25)!important}
.lt{position:absolute;left:72px;top:250px;font-family:JBM;font-weight:700;font-size:27px;letter-spacing:.14em;color:#F6F5F1;background:rgba(30,58,50,.92);padding:14px 22px 14px;border-radius:14px;text-transform:uppercase}
.lt i{display:inline-block;width:12px;height:12px;border-radius:50%;background:#10B981;margin-right:12px;vertical-align:2px}
.lt s{display:block;text-decoration:none;font-weight:500;font-size:22px;letter-spacing:.04em;text-transform:none;font-style:italic;color:#A7F3D0;margin-top:6px}
.endc{position:absolute;inset:0;background:#F6F5F1}
.endc .lg{position:absolute;left:0;right:0;top:400px;display:flex;justify-content:center;align-items:center;gap:22px}
.endc .lg img{height:96px}
.endc .lg b{font-family:Bakbak;font-weight:400;font-size:92px;color:#1E3A32;letter-spacing:-.01em}
.endc .h{position:absolute;left:80px;right:80px;top:640px;text-align:center;font-family:Bakbak;font-size:96px;line-height:1.22;color:#1E3A32}
.endc .cta{position:absolute;left:0;right:0;top:1000px;display:flex;justify-content:center}
.endc .cta div{background:#10B981;color:#fff;font-family:Bakbak;font-size:66px;padding:32px 76px 38px;border-radius:99px;box-shadow:0 14px 30px rgba(16,185,129,.30)}
.endc .url{position:absolute;left:0;right:0;top:1230px;text-align:center;font-family:JBM;font-weight:600;font-size:38px;letter-spacing:.06em;color:#1E3A32}
.endc .pg{position:absolute;left:690px;top:1430px;width:330px;transform-origin:50% 100%;filter:drop-shadow(0 18px 18px rgba(30,58,50,.22))}
"""

js = '''
const PRESSES=%s, BRIDGE=%s, PHIN=%s, CAPS=%s, TYPING=%s;
function custom(t){
  const el=document.getElementById('typed'); if(el){ el.innerHTML='<span class="ph"></span>';
  document.getElementById('snd').style.display='none'; document.getElementById('mic').style.display='flex'; document.getElementById('cam').style.display='inline';
  const sub=document.getElementById('sub'); sub.textContent = (t>TYPING[0]&&t<TYPING[1])?'typing…':'online'; }
  for(const [id,a,b] of PRESSES){ const bt=document.querySelector('#'+id+' .btn'); if(!bt) continue;
    const on=t>=a&&t<b+0.15; bt.classList.toggle('press',on);
    if(on){ const p=Math.min(1,(t-a)/(b+0.15-a)); bt.style.setProperty('--s',(0.55+0.75*p).toFixed(3)); bt.style.setProperty('--o',(1-0.55*p).toFixed(3)); } }
  const cap=document.getElementById('cap');
  cap.style.setProperty('top', (t<BRIDGE?CAPS[0]:(t<PHIN?CAPS[1]:CAPS[2]))+'px','important');
  const R=[0,-3,1,3,-1,2];
  document.querySelectorAll('.wob').forEach((e,i)=>{ e.style.transform='rotate('+R[(Math.floor(t*6)+i*2)%%6]+'deg)'; });
}''' % (json.dumps(PRESSES), BRIDGE, PH_IN, json.dumps([CAP_EXPL, CAP_BRIDGE, CAP_PROD]), json.dumps(TYPING))

build('overlay.html', "\n".join(parts), chunks, js, D)
h = open('overlay.html').read()
extra2 = globals().get("EXTRA2", "")
h = h.replace('</style>', extra2 + CSS + '</style>', 1)
open('overlay.html', 'w').write(h)
json.dump(dict(sends=sends, recv=recvs, dur=D, ENDT=ENDT, presses=[p[1] for p in PRESSES],
               chunks=[[w['text'] for w in c] for c in chunks]), open('timing.json', 'w'))
print('ok', [' '.join(w['text'] for w in c) for c in chunks])
