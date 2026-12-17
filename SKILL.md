---
name: documentary-hook-reel
description: >-
  Use when making a Vcents "documentary hook" reel (9:16, 1080x1920, 30 fps, about 25-30 s) in a
  claymation look: a deadpan documentary explanation of something unrelated to Vcents that flows
  into Vcents as a continuation, with a punchline and the "Try it now for free" call to action.
---
# Vcents documentary-hook reel (claymation)

Make a 25-30 s vertical reel for Instagram Reels, TikTok or YouTube Shorts. It opens like a short,
deadpan documentary about something unrelated to Vcents (the approved example: how homing pigeons find
their way home). The explanation then flows **naturally into Vcents as a continuation, not a contrast**,
the Vcents WhatsApp chat plays out on a clay desk, and the reel ends on the punchline's payoff and the
call to action. Everything is in a handmade clay / claymation look.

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

Worked example: **the clay homing pigeon reel** (approved; `examples/pigeon/`, `prompts/pigeon-example.md`).

This skill works with any AI coding agent (Claude Code, Cursor, another agent) that can run shell
commands and read files. Generation is optional and pluggable: ElevenLabs is the default, OpenAI is
built in for images and speech, and any other tool works if you drop the files in. The local build
scripts never need an API key. Paths below are relative to the kit folder (the folder that holds this file).

**Never post or upload anything.** Deliver the files and get a human's approval before anything is posted.

## Brand rules (check every deliverable against these)
- Colours: cream **#F6F5F1**, forest **#1E3A32**, emerald **#10B981**.
- Captions: word by word, **bold uppercase**, white with a forest stroke, the word being spoken in
  **emerald**. Keep them out of the Instagram UI zones: nothing in the top ~250 px or the bottom ~400 px.
- Call to action: **"Try it now for free"**.
- No pricing and no QR codes anywhere.
- English names only. Phone numbers only from the Ofcom drama range (07700 900xxx).
- Reminders are **never sent automatically**: Vcents asks before anything goes out.
- Payments are **account-to-account via Open Banking**, from the payer's own banking app. Never cards.
- No unconfirmed feature claims. Say **"a few taps"**, never an exact number of taps.
- The brand is pronounced **"Vee-cents"**: spell it "Vee-cents" in text sent to TTS. On screen it is "Vcents".
- Output: **1080x1920, 30 fps**, H.264 + AAC, about **-14 LUFS** integrated (true peak at or below -1.5 dBTP).
- **No music baked in.** The trending sound is added in the app. A public-domain music bed is an option
  only if the user asks for it; then also deliver the version without music.
- **No shaking stills.** A still scene is either animated with image-to-video or moves only with a smooth
  slow push-in.
- **Overlays never cover faces.** Move captions or cards to a calm area instead.
- **Every scene fills the frame** edge to edge: no borders or empty margins.
- The hook subject **does not appear while the reel talks about Vcents** (product part). It may return in
  a corner of the end card.
- **Get human approval before posting.**

## Choose your tools
**Ask the user which tools they have before generating anything.** Do not assume ElevenLabs or Runway.
Images, video and voice can each come from a different tool. If they have no API key, use the
bring-your-own route and do not spend credits.

| Step | Default | Also in this kit | Any other tool |
|---|---|---|---|
| Clay stills | ElevenLabs `gemini-3-pro-image` | `--provider openai` (GPT Image, portrait `1024x1536`) | Runway (Nano Banana Pro was used for the pigeon stills), Higgsfield, ChatGPT, Midjourney, Gemini, Ideogram, Flux. Save `img/<name>.png`. |
| Animated clips | ElevenLabs image-to-video | not called for OpenAI | Runway (Kling 3.0 and Gen-4 Turbo were used for the pigeon clips), Higgsfield, Kling, Pika, Sora, Veo, CapCut. Save `vid/<name>.mp4`. |
| Voice | ElevenLabs TTS, a British documentary narrator | `--provider openai` (`gpt-4o-mini-tts`) | Any TTS or a recording. Save `vo/take.wav` or `vo/take.mp3`. |
| Caption timing | local faster-whisper | — | `--words vo/words.json`, or `--even-text` for a rough even split. No API. |

Copy-paste prompts for any image or video tool are in `prompts/`: `style-block.md` (append to every image
prompt), `image-prompts-template.md`, `video-prompts-template.md`, `hook-topic-template.md`,
`script-template.md`, `bridge-and-punchline.md`, and the worked example `pigeon-example.md`.

File specs the build expects:
- Images: PNG or JPG, vertical 9:16, ideally 1080x1920 or larger. No text in the picture.
- Clips: MP4 or MOV, vertical 9:16, about 5 seconds, 24 fps is fine. Audio is ignored. A shorter clip holds its last frame.
- Voice: WAV or MP3, speech only, no music.
- Words, if you time them by hand: JSON `[{"w": "A", "s": 0.00, "e": 0.16}]` or lines `0.00 0.16 A`, matching the final wav.

```bash
python scripts/generate.py projects/<name> images --dry-run
python scripts/generate.py projects/<name> images --provider openai --dry-run
python scripts/generate.py projects/<name> images --provider manual
python scripts/check_assets.py projects/<name>
```

`--dry-run` does not call the network and does not need a key. To add another provider, subclass
`Provider` in `scripts/providers.py`, register it, and add the key name to `.env.example`.

## 0. Before you start
- **Ask which tools the user has** (images, video, voice), using the table above, and wait for the answer
  before generating. Then pick `elevenlabs` (default), `openai`, or `manual`.
- Ask for any topic ideas or constraints, and whether they want music (default: none).
- Create a project folder, e.g. `projects/<name>/`, and copy the JSON files from
  `examples/pigeon/project/` (`project.json`, `prompts.json`, `timeline.json`, `overlays.json`).
- If they use ElevenLabs, check the credit balance (read-only): `python scripts/generate.py projects/<name> credits`.
  A reel like the pigeon one needs about 7 stills, 6 clips and 1-2 narration calls. Skip this when they
  bring their own files.

## 1. Pick the hook topic
Template: `prompts/hook-topic-template.md`. Propose 3-5 candidates with their opening line and bridge,
and let the user choose.

Keep a topic only if all are true:
1. **Unrelated to money.** The viewer should think they are watching a documentary, not an ad.
2. **A real explanation.** There is something to explain: how or why it works, in two or three steps.
3. **True and simple.** One-sentence facts, no caveats.
4. **A natural continuation exists.** The explanation ends on an open line (a mystery, a list of reasons)
   that a sentence about Vcents can finish without changing subject. If the only link is a comparison, drop it.
5. **Visual in clay.** One clear subject, readable on a phone, easy to keep consistent.
6. **Warm and a bit funny**, never gross, violent or scary. Deadpan tone.
7. **Short.** The explainer fits in about 13-14 s of narration.

Anti-examples (rejected ideas):
- **Paper plane** (a plane or invoice shot into a curved pipe: "What happens if you send an invoice and
  nobody pays it?"). It starts from invoices, so it is about money from the first second; the plane is a
  metaphor for an invoice, not an explanation.
- **Boomerang** ("Throw a boomerang... it always comes back. Now imagine your money did the same.").
  Nothing to explain, and the link is a comparison, the contrast move this format avoids.
- **Dominoes** ("One small push starts a chain reaction. But where does it end? In your WhatsApp.").
  Cause and effect without an explanation; the turn is a location gag, not the next step of an explanation.

## 2. Write the script, bridge and punchline
Templates: `prompts/script-template.md`, `prompts/bridge-and-punchline.md`.

Structure (pigeon timings):
1. **Hook (0-4.5 s):** a small wonder, stated plainly. "A homing pigeon can be released hundreds of miles
   from home... and still find its way back."
2. **Explanation (4.5-11 s):** two or three real reasons. "It reads the position of the sun, it senses the
   Earth's magnetic field, and it remembers every landmark it passed."
3. **Open end (11-13.5 s):** "Scientists still argue about how."
4. **Bridge (14.3-16 s):** the continuation. "One of the main reasons is that with Vcents you can send
   payment links on WhatsApp and keep track of who has paid."
5. **Product (16-23.5 s):** "They pay from their banking app and the receipt lands in your chat."
6. **Close (23.6-26 s):** "Vcents on WhatsApp. Try it now for free."
7. **End card (24.9-27.6 s):** logo and wordmark, "Vcents on WhatsApp.", "Try it now for free" button, v-cents.com.

About 85-95 words, 25-30 s finished.

**The bridge is a continuation.** It must sound like the next sentence of the same explanation, as if
Vcents were one more reason on the list. Keep the explanation open (end on the mystery line) and answer it
with "One of the main reasons is that with Vcents...".

**Why the v1 contrast was rejected:** v1 said "Scientists still argue about how. But it always comes home.
**Unlike the money Dan owes you.**" "But it always comes home" closes the explanation, and "Unlike the
money Dan owes you" then adds a comparison. The viewer hears the documentary end and an ad begin. The
continuation keeps one continuous explanation and lets Vcents arrive as its answer.

**Punchline rules:**
- The punchline is the bridge itself: the surprise is that the documentary's answer is Vcents.
- Deadpan narrator; no wink, no "speaking of money".
- No contrast or comparison words: unlike, but unlike, imagine if, just like, the same way.
- No extra joke after the bridge; go straight into what Vcents does, in two short factual sentences.
- Product lines follow the brand rules: banking app, never cards; no pricing, QR codes or exact tap counts.
- Get the user's OK on the script and bridge before generating voice or pictures.

## 3. Voice
- **ElevenLabs (default):** `python scripts/generate.py projects/<name> voices documentary` lists voices.
  The pigeon reel used "Theo - British Documentary Narrator", id `AElJWPozA0yQRFqsLcYl`, model `eleven_v4`.
  `python scripts/generate.py projects/<name> tts --out vo/take1.mp3`
- **OpenAI:** `python scripts/generate.py projects/<name> tts --provider openai --out vo/take1.mp3`.
- **Any other voice:** read the script into any TTS or record it. Save `vo/take.wav` or `vo/take.mp3`.
- Write "Vee-cents" in the TTS text. Keep the delivery calm and serious; the comedy is in the straight face.
- Tighten and speed up: `python scripts/prepare_vo.py projects/<name> vo/take1.mp3 --name vo` (pauses over
  0.45 s cut to 0.38 s, then 1.07x). It aligns words locally with faster-whisper.
- **No faster-whisper:** add `--no-align`, then `python scripts/align_words.py <build>/vo/vo.wav <build>/vo/vo_words.json --words vo/words.json`
  or `--even-text "<script>"`. Caption timing never needs an API key.
- Check the transcript: fix punctuation, and map words Whisper spells differently ("vsense" -> "Vcents")
  in `display_map`.
- If only a phrase changes after the edit is locked, splice it with `scripts/splice_phrases.py` instead of
  swapping in a new full take.

## 4. Clay stills (anchor first)
Templates: `prompts/image-prompts-template.md`, `prompts/style-block.md`.
- Put prompts in `prompts.json`. The same text can be pasted into any image tool.
- Generate the hook shot first (2 variants if possible) and mark it `"anchor": true`. Every later still
  uses the anchor plus a style reference (`assets/style/clay-*.jpg`) and starts with "Same handmade
  claymation stop-motion look and the exact same <subject> as the reference."
- Shot list: hook, one shot per reason (2-3), end of explanation, overhead desk for the bridge, the
  empty desk without the subject, and a cut-out of the subject on a plain background for the end card.
- `python scripts/generate.py projects/<name> images` (ElevenLabs), `--provider openai`, or save your own
  stills as `img/<name>.png` and check with `--provider manual`.
- Check: same subject, same clay look, no text, frame filled, centre of the desk empty.

## 5. Animate (image-to-video)
Template: `prompts/video-prompts-template.md`.
- One clip per shot, about 5 s, no audio. Real motion only; never shake a still.
- ElevenLabs: `python scripts/generate.py projects/<name> videos`. Any other tool (Runway, Higgsfield,
  Kling, ...): make the clips there and save `vid/<name>.mp4`.
- Keep the overhead desk camera locked off. Check strips of frames for drift and use only the clean part.

## 6. Background
- Describe the edit in `timeline.json` (segments, and `remove_subject` for the product part).
- `python scripts/build_background.py projects/<name>` writes `build/bg.mp4`.
- Clips keep their own motion (`"step_fps": 30`); set 12 for a chunkier stop-motion step.
- **Product part:** the hook subject must be gone from the moment Vcents is first mentioned. In the pigeon
  reel the desk pigeon fades out over 0.12 s starting just before "Vcents" (16.0 s), replaced inside a mask
  by the empty clay desk plate. Make the plate by generating the desk without the subject, or by painting
  the subject and its shadow out of a desk frame. If the subject is not in the bridge shot, omit `remove_subject`.

## 7. Overlays, captions, phone and end card
- Make the receipt: `python scripts/make_receipt.py <out.png> '<json values>'` (English names, drama-range numbers).
- Fill `overlays.json`: label chip, caption positions, chat rows and times, end card.
- `python scripts/build_overlay.py projects/<name>` writes `build/overlay.html` and `build/timing.json`.
- `python scripts/render_overlay.py projects/<name>` writes transparent PNG frames to `build/frames/`.
  Use `--only 7.5,18.6` to check single moments.
- Layout of the approved reel:
  - Documentary label chip top left (x 72, y 250) for the first ~3.5 s: title and Latin name.
  - Captions: explainer at top 1330 (low-middle); bridge shot (from 14.3 s) at top 760; product part
    (phone on screen, from 16.3 s) at top 236, above the phone. Captions stop before the end card
    (`captions_until`).
  - WhatsApp phone: zoom 1.85, x 168, y 353, so the chat is centred vertically in the frame; "Vcents Pay"
    header. No hook subject on or near the phone.
  - Chat: the tradesperson's request, invoice card with "Payment link included" and a "Send to <name>"
    button, "Send to <name>", "Invoice sent", "<name> paid £N. From his/her/their banking app, straight
    into your account.", receipt image (about 3 s on screen).
  - End card: cream; logo and wordmark centred; headline, emerald button with generous padding, URL; the
    subject cut-out in the bottom-right corner is fine.
- **Match the real WhatsApp UI.** Before building or changing the phone, bubbles or buttons, look at the
  screenshots in `reference/whatsapp/` and its README.

## 8. Audio, assembly, loudness
- `python scripts/mix_audio.py projects/<name>`: voice (offset 0.2 s) plus soft send/receive pops on chat
  rows, no music. Writes `build/audio/final.wav` at about -14 LUFS (two-pass loudnorm plus correction).
- `python scripts/assemble.py projects/<name> --version v1` writes `out/reel-<name>-v1.mp4`.
- `python scripts/make_cover.py projects/<name>`: background frame plus "A short documentary" badge and a
  title with one emerald word.
- `python scripts/loudness.py out/reel-<name>-v1.mp4`: about -14 LUFS, 1080x1920, 30 fps, 25-30 s.

## 9. QA checklist
- [ ] `python scripts/contact_sheet.py out/<reel>.mp4 out/qa-contact-sheet.png`: every scene fills the
      frame, same clay subject throughout, no text artefacts in the clay.
- [ ] The bridge reads as a continuation; no "unlike", "imagine" or other contrast.
- [ ] No hook subject anywhere from the first "Vcents" to the end card; the subject on the end card is only in a corner.
- [ ] Phone chat centred vertically; captions above the phone, readable, inside the safe zones, never on the end card.
- [ ] End card centred and airy.
- [ ] `python scripts/check_motion.py out/<reel>.mp4 desk=19-24`: no shaking stills.
- [ ] Transcript of the final audio matches the script; the brand is heard as "Vee-cents" (Whisper writes "vSense").
- [ ] About -14 LUFS, 1080x1920, 30 fps, 25-30 s, no music.
- [ ] Brand rules: no pricing, QR codes, cards, auto-reminders or exact tap counts. English names.
- [ ] Deliver: MP4, cover PNG, caption text (hook line that repeats the joke, short body, "Try it now for
      free: https://v-cents.com", 3-4 hashtags), and notes with credits used and known flaws.
- [ ] **Stop here and get human approval before anything is posted.**

## Pitfalls
- A contrast line ("Unlike...") breaks the format even when it is funny.
- Closing the explanation ("But it always comes home.") before the bridge leaves nothing to continue.
- The hook subject left in the product part distracts from the chat.
- Captions over the chat: move them above the phone during the product part.
- Image models write words on props; say "no text" and check.
- Image-to-video can morph the clay subject; use only the clean part of a clip.
