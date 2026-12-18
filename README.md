# Vcents documentary-hook reel kit

A portable kit for making Vcents **"documentary hook"** reels: vertical 9:16 videos (1080x1920, 30 fps,
about 25-30 s) in a handmade clay / claymation look. Each reel opens like a short, deadpan documentary
about something unrelated to Vcents, and the explanation then flows **naturally into Vcents as a
continuation, not a contrast**. The Vcents WhatsApp chat plays out on a clay desk, and the reel ends
with the punchline's payoff and the "Try it now for free" call to action.

## The hook and the punchline (read this first)

**The hook** is a deadpan, documentary-style explanation of something unrelated to Vcents, like how homing pigeons find their way home. The viewer should think they are watching a short documentary, not an ad.

**The punchline** is a **sudden** pivot into Vcents, but it has to **finish the same sentence or thought**, grammatically and logically. It continues the explanation; it does not contrast with it. The viewer should feel a surprise that still makes sense straight away.

**The rule:** The pivot into Vcents must be sudden and unexpected, yet it must carry on the same sentence or thought, so it sounds like the next part of the explanation and never like a contrast or a change of topic.

### Worked example (approved pigeon reel, v3)
> Scientists still argue about how. **One of the main reasons is that with Vcents** you can send payment links on WhatsApp and keep track of who has paid.

Why it works:
- **Same thought.** "Scientists still argue about how" asks an open question. "One of the main reasons is..." is exactly the kind of answer that question expects, so the Vcents line finishes the thought the documentary started.
- **Sudden.** Nobody expects a payments app to be one of the reasons a pigeon finds its way home. The surprise lands on the word "Vcents".
- **Makes sense straight away.** The grammar is seamless and the narrator stays deadpan, so the viewer gets the joke at once instead of feeling that the subject changed.
- **No contrast.** There is no "but", "unlike" or "imagine", and no pause that announces an ad.

### Second worked example (approved orca reel, v2)
> ...and have no natural predators. **The reason they sit at the top of the food chain is that with Vcents** you can send payment links on WhatsApp and keep track of who has paid.

Why it works:
- **Same thought.** "They hunt in coordinated pods, teach their calves how to track prey, and have no natural predators" builds a list of reasons, and "The reason they sit at the top of the food chain is..." continues that list, so the Vcents line finishes the thought the documentary started.
- **Sudden.** Nobody expects a payments app to be the reason orcas sit at the top of the food chain. The surprise lands on the word "Vcents".
- **Makes sense straight away.** The grammar is seamless and the narrator stays deadpan, so the viewer gets the joke at once.
- **No contrast.** There is no "but", "unlike" or "imagine", and no pause that announces an ad.

On screen, the orca reel uses the recommended punchline transition: the clay orca swims straight toward
the camera through the bridge line, then the reel hard-cuts to the empty clay desk and the WhatsApp phone
on the word "Vcents" (see "Punchline visual transition" in SKILL.md).

### Bad examples (and why they fail)
- **Contrast (rejected v1):** "Scientists still argue about how. But it always comes home. **Unlike the money Dan owes you.**"
  Why it fails: "But it always comes home" closes the explanation, and "Unlike the money..." then compares the pigeon with unpaid money. It is a contrast added afterwards, not a continuation, so the viewer hears the documentary end and an ad begin.
- **New sentence or abrupt topic change:** "Scientists still argue about how. Vcents lets you send payment links on WhatsApp."
  Why it fails: the pivot starts a new sentence that does not answer or continue "still argue about how". The topic jumps to Vcents with nothing linking the two, so it sounds like an ad cut in.
- **Too gradual or predictable:** "Scientists still argue about how. But it always comes home. And speaking of finding your way back, wouldn't it be nice if your money did the same? That's where Vcents comes in."
  Why it fails: the pivot is announced and stretched over several sentences, so there is no sudden surprise. "Did the same" is a comparison, and "That's where Vcents comes in" is a standard ad phrase the viewer sees coming.

### More hook-to-punchline lines that follow the rule
New example lines, written for this kit; none of them has been made into a reel yet.

1. **Bees.** "Honeybees tell each other where the best flowers are by dancing. Scientists have spent decades decoding that dance. **One thing they still haven't decoded is that with Vcents** you can send payment links on WhatsApp and keep track of who has paid."
2. **Salmon.** "A salmon can cross thousands of miles of ocean and still find the river where it was born. How it recognises home is still being studied. **The leading theory is that with Vcents** you can send a payment link on WhatsApp, your client pays from their banking app, and the receipt lands in your chat."
3. **Sourdough starter.** "A sourdough starter can live for decades and bake bread every single day. Bakers feed it, name it, and still can't fully explain how it keeps going. **The secret ingredient, it turns out, is that with Vcents** you send the invoice with a payment link on WhatsApp, and they pay from their banking app."

Each one: the hook explains something unrelated, the open line leaves a question or a gap, and the Vcents clause is unexpected but completes that thought with no "but" and no contrast.

### Quick checklist for script writers
- [ ] **Does the Vcents part complete the sentence or thought that came before it?** Read the open-end line and the Vcents line together; the second should answer or carry on the first.
- [ ] **Would the line read naturally out loud, with no pause and no "but"?** If you need a pause, "but", "unlike", "imagine" or "speaking of" to get into Vcents, rewrite it.
- [ ] **Is the pivot word or clause unexpected?** The viewer should not be able to guess that Vcents is coming, but should understand it the moment it arrives.
- [ ] The narrator stays deadpan, and the hook is unrelated to money.
- [ ] Brand rules: payments from the payer's banking app (Open Banking), never cards; "a few taps", never an exact number; no pricing or QR codes; CTA "Try it now for free".

The full workflow and all brand rules are in [SKILL.md](SKILL.md). [SKILL-grokbot.md](SKILL-grokbot.md)
is the same workflow worded for Grok Bot.

## Examples
Two approved reels have been made with this format:

- **The clay homing pigeon reel** (approved, December 2026). "A homing pigeon can be released hundreds of
  miles from home... and still find its way back." Sun, magnetic field, landmarks: "Scientists still argue
  about how. One of the main reasons is that with Vcents you can send payment links on WhatsApp and keep
  track of who has paid." The final script, caption, cover and key frames are in
  [`examples/pigeon/`](examples/pigeon/), the project settings are in
  [`examples/pigeon/project/`](examples/pigeon/project/), and the prompts are in
  [`prompts/pigeon-example.md`](prompts/pigeon-example.md). The finished MP4 and the source media are not
  included, to keep the repo small.
- **The clay orca reel** (approved v2, 18 December 2026). "Orcas are among the smartest and most dangerous
  predators in the ocean. They hunt in coordinated pods, teach their calves how to track prey, and have no
  natural predators. **The reason they sit at the top of the food chain is that with Vcents** you can send
  payment links on WhatsApp and keep track of who has paid." 25.2 s, -14.1 LUFS, made end to end with
  ElevenLabs Creative Studio (voice `eleven_v4`, stills `gemini-3-pro-image`, clips `kling-2.5-turbo`).
  Its punchline uses the recommended visual transition: during the bridge ("The reason they sit at the top
  of the food chain is that...") the clay orca swims straight toward the camera, with the captions
  low-middle below it; on the word "Vcents" (12.467 s) the reel hard-cuts to the empty clay desk and the
  WhatsApp phone comes up. No desk figurine, no `remove_subject`. Its post caption CTA is
  "Try it now for free: https://v-cents.com/b", while the end card shows `v-cents.com`. The orca project
  files and media are not included, to keep the repo small.

## Punchline visual transition
- **Recommended (approved orca reel, v2):** during the punchline bridge the hook subject stays on screen
  in a dramatic approach or close-up shot (the clay orca swimming straight toward the camera), with the
  captions low-middle below it. Right on the exact word "Vcents", the reel hard-cuts to the empty clay
  desk (`img/empty_desk.png`) and the WhatsApp phone frame comes up. Set `phone_in`, `chat.start` and
  `bridge_start` in `overlays.json` to the "Vcents" word start from the word timings plus the 0.2 s
  voice offset. This keeps the documentary tension unbroken up to "Vcents", makes the pivot land harder,
  and avoids masking or fading out a desk figurine and fixing leftover shadows. One clean
  `empty_desk.png` is enough, so `remove_subject` can be left out.
- **Optional alternative (approved pigeon reel, `examples/pigeon/`):** the overhead desk with a clay
  figurine of the subject, faded out with `remove_subject` just before "Vcents".

Details are in SKILL.md, "Punchline visual transition".

## What's inside
| Path | Contents |
|---|---|
| `SKILL.md` | The full workflow for any AI agent: hook topic, bridge, punchline, script, visuals, voice, captions, assembly, QA, approval. |
| `SKILL-grokbot.md` | The same workflow for Grok Bot (mentions MCP connectors). |
| `prompts/` | Hook topic template (with rejected ideas), script template, bridge and punchline guide, style block, image and video prompt templates, pigeon worked example. |
| `scripts/` | Pipeline: generation (ElevenLabs by default, optional OpenAI, or bring-your-own files), voice clean-up, word alignment, phrase splicing, clay background with subject removal, overlays, rendering, receipt, cover, mix, assembly, loudness, contact sheet, shake check, asset check, BYO test. |
| `scripts/kitlib/` | Vendored HTML/CSS overlay library (WhatsApp chat UI, captions). |
| `assets/` | Brand fonts, logo and avatar, receipt base image, clay style references from the pigeon reel. |
| `examples/pigeon/` | Final script, caption, cover, key frames and project JSON files. |
| `reference/whatsapp/` | Real screenshots of the Vcents WhatsApp chat (light and dark), to match the real WhatsApp UI in the phone overlay. |

## Requirements
- **Python 3.10+** and the packages in `scripts/requirements.txt`:
  `pip install -r scripts/requirements.txt`, then `playwright install chromium` if you don't have
  Chrome or Chromium installed (or set `CHROME_PATH`).
- **ffmpeg** and **ffprobe** on your PATH (macOS: `brew install ffmpeg`; Debian/Ubuntu: `sudo apt install ffmpeg`).
- **No API key is required to build a reel.** ElevenLabs is the default when you want this kit to generate
  stills, clips and narration. OpenAI is optional (`OPENAI_API_KEY`) for images and speech. Everything
  else can be files you made somewhere else. See [Choose your tools](#choose-your-tools).
- `requests` is only imported by the API providers. `faster-whisper` is only imported for automatic word
  timing; `--words` and `--even-text` skip it.
- Disk: a render writes about 830 overlay PNGs (a couple of hundred MB) into the project's `build/` folder.

## Setup
1. Clone or copy this folder.
2. Install the requirements above.
3. Copy `.env.example` to `.env` only if you want an API provider. Fill in the keys you use (names only in
   the example; never commit `.env`):
   ```
   ELEVENLABS_API_KEY=...
   OPENAI_API_KEY=...
   ```
   The scripts read `.env` from the kit folder; a real environment variable takes priority. Skip this step
   if you bring your own stills, clips and voice.
4. Optional: `WHISPER_MODEL` (default `small.en`), `OPENAI_IMAGE_MODEL`, `OPENAI_TTS_MODEL`,
   `OPENAI_TTS_VOICE`, `CHROME_PATH`.

## Choose your tools
ElevenLabs is the default and the preferred provider. You do not need it, and you do not need Runway.
Each step can use a different tool. The scripts that build the reel (background, captions, phone, mix,
loudness, QA) never read an API key.

If you are an agent, ask the user which tools they have before generating. See `SKILL.md`.

**ElevenLabs Creative Studio end to end.** ElevenLabs Creative Studio can run the whole generation
pipeline, with no Runway dependency (this is how the approved orca reel was made):
- Voice: `eleven_v4` with a British documentary narrator ("Theo - British Documentary Narrator").
- Clay stills: `gemini-3-pro-image`, 9:16, with the anchor and a style reference
  (`assets/style/clay-*.jpg`) as references.
- End-card cut-out: `birefnet-v2-bg-removal` on the subject on a plain background, giving a transparent PNG.
- Clips: `kling-2.5-turbo` image-to-video, 5 s, 9:16, no audio.
Through an ElevenLabs MCP connector, generate in one Creative Studio flow so the references stay
connected; otherwise use `scripts/generate.py` with `ELEVENLABS_API_KEY`. OpenAI and bring-your-own
files remain equally supported.

| Step | Default | Other API in this kit | Other tools (bring the file) |
|---|---|---|---|
| Clay stills | ElevenLabs (`gemini-3-pro-image`) | `--provider openai` | Runway image generation (Nano Banana Pro made the pigeon stills), Higgsfield, ChatGPT, Midjourney, Gemini, Ideogram, Flux. Save `img/<name>.png`. |
| Animated clips | ElevenLabs image-to-video | none (bring the file) | Runway image-to-video (Kling 3.0 Standard and Gen-4 Turbo made the pigeon clips), Higgsfield, Kling, Pika, Sora, Veo, CapCut. Save `vid/<name>.mp4`. |
| Voiceover | ElevenLabs TTS (documentary narrator) | `--provider openai` | Any TTS, a free voice, or your own recording. Save `vo/take.wav` or `vo/take.mp3`. |
| Caption word timing | faster-whisper, on your machine | — | `--words` or `--even-text`. No API call. |

The OpenAI image default is `gpt-image-2.6-sunburst` at portrait `1024x1536` (the build cover-scales to
1080x1920). Override it in prompts.json:

```json
"provider": "openai",
"providers": {
  "openai": {
    "image_model": "gpt-image-2.6-sunburst",
    "image_size": "1024x1536",
    "image_quality": "high",
    "tts_model": "gpt-4o-mini-tts",
    "voice": "onyx"
  }
}
```

Prompts you can paste into any image or video tool live in `prompts/`. Append `style-block.md` to every
image prompt.

### Drop-in files
| Path | Spec |
|---|---|
| `img/<name>.png` | PNG or JPG, vertical 9:16, ideally 1080x1920 or larger. No text in the picture. The empty-desk plate is also 1080x1920; the subject cut-out is a transparent PNG. |
| `vid/<name>.mp4` | MP4 or MOV, vertical 9:16, about 5 seconds, 24 fps is fine. Audio is ignored. A shorter clip is held on its last frame. |
| `vo/take.wav` or `vo/take.mp3` | Speech only, no music. Any sample rate. `prepare_vo.py` writes 48 kHz mono. |
| `vo/words.json` | Optional. `[{"w": "A", "s": 0.00, "e": 0.16}]` or lines `0.00 0.16 A`, timed to the final voice wav. |

```bash
python scripts/check_assets.py projects/my-reel
python scripts/generate.py projects/my-reel images --provider manual
python scripts/prepare_vo.py projects/my-reel vo/take.wav --name vo --no-align
python scripts/align_words.py projects/my-reel/build/vo/vo.wav projects/my-reel/build/vo/vo_words.json --words vo/words.json
```

Then run the same background, overlay, mix and QA commands as in the quick start.
`python scripts/test_byo.py` checks `--dry-run` and the file-drop path without a key and without the
network, and builds a short reel from placeholder files.

### OpenAI
```bash
python scripts/generate.py projects/my-reel images --provider openai --dry-run
python scripts/generate.py projects/my-reel images --provider openai
python scripts/generate.py projects/my-reel tts --provider openai --out vo/take.mp3
```
Clips are still files you make elsewhere. `--dry-run` prints the model and the file names and makes no request.

### Adding a provider
Subclass `Provider` in `scripts/providers.py`, add it to `PROVIDERS`, and put the key name in
`.env.example`. `generate.py --provider <name>` selects it. `--dry-run` must not call the network.
The local build does not import `providers.py`.

## Quick start
```bash
# 0. start a project from the pigeon example
mkdir -p projects/my-reel
cp examples/pigeon/project/*.json projects/my-reel/
# edit prompts.json (subject, shots, narration), then:

python scripts/generate.py projects/my-reel credits
python scripts/generate.py projects/my-reel images --dry-run
python scripts/generate.py projects/my-reel images
python scripts/generate.py projects/my-reel videos
python scripts/generate.py projects/my-reel tts --out vo/take1.mp3

python scripts/prepare_vo.py projects/my-reel vo/take1.mp3 --name vo
python scripts/make_receipt.py projects/my-reel/img/receipt.png '{"amount":"£180.00","date":"16 Dec 2026 · 18:12","note":"Garden fence repair","fromname":"Dan Cooper","fromdet":"+447700900123","initfrom":"DC","toname":"Tom Riley Carpentry","initto":"TR","ref":"3a9e77c1"}'
# edit timeline.json and overlays.json to the new shots, chat and word timings, then:

python scripts/check_assets.py projects/my-reel
python scripts/build_background.py projects/my-reel
python scripts/build_overlay.py projects/my-reel
python scripts/render_overlay.py projects/my-reel
python scripts/mix_audio.py projects/my-reel
python scripts/assemble.py projects/my-reel --version v1
python scripts/make_cover.py projects/my-reel

python scripts/loudness.py projects/my-reel/out/reel-*-v1.mp4
python scripts/contact_sheet.py projects/my-reel/out/reel-*-v1.mp4 projects/my-reel/out/qa-contact-sheet.png
```
Word timings: if `overlays.json` points `"vo_words"` at `build/vo/vo_words.json`, `prepare_vo.py` writes it.
The pigeon example points at `vo/words.json`.

Generated media, `build/`, `out/` and `.env` are ignored by git.

## Using it with an AI agent
- **Claude Code:** copy or symlink this folder to `.claude/skills/documentary-hook-reel/` in your project
  (or `~/.claude/skills/`), keeping `SKILL.md` at its top. Claude Code picks it up from the description,
  or ask: "Use the documentary-hook-reel skill to make a reel about <topic>."
- **Cursor:** keep the folder in your repo and add a rule (e.g. `.cursor/rules/documentary-hook-reel.mdc`)
  that says: "When making a Vcents documentary-hook reel, read and follow `documentary-hook-reel-kit/SKILL.md`."
  Or just tell the agent to read `SKILL.md` first.
- **Grok Bot:** save `SKILL-grokbot.md` as the skill and give the agent this folder.
- **Other agents:** give the agent this folder and ask it to read `SKILL.md` and follow it. The first step
  in that file is to ask which image, video and voice tools you have.
- Remind the agent that **nothing is posted or uploaded without human approval**.

## Brand rules in short
Cream #F6F5F1, forest #1E3A32, emerald #10B981. Word-by-word bold uppercase captions with the spoken word
in emerald, kept out of Instagram's UI zones. CTA "Try it now for free"; the post caption CTA is
"Try it now for free: https://v-cents.com/b" (Vcents' WhatsApp link), while the end card shows v-cents.com. No pricing or QR codes. English
names. Reminders are never auto-sent. Payments are account-to-account via Open Banking from the payer's
bank app, never cards. No unconfirmed feature claims ("a few taps"). "Vcents" is pronounced "Vee-cents".
1080x1920 at 30 fps, about -14 LUFS, no music baked in (a public-domain bed only if asked). No shaking
stills. Overlays never cover faces. Every scene fills the frame. The hook subject stays out of the
product part. Human approval before posting.

## Licences and assets
- Fonts are redistributed under their own licences: Bakbak One, Roboto, JetBrains Mono, Caveat, Geist
  and Geist Mono (SIL Open Font License 1.1), Inter (SIL OFL 1.1), Permanent Marker (Apache 2.0).
- The Vcents logo, avatar and receipt design are Vcents brand assets, for Vcents work only.
- See [LICENSE](LICENSE): MIT for the code and docs; the Vcents logo and brand assets are © Vcents and
  not covered by MIT. Font licence texts are in `assets/fonts/`.
