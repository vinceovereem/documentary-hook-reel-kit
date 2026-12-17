# Worked example: the clay homing pigeon reel (approved v3)

Finished reel: 27.6 s, 1080x1920, 30 fps, -14.1 LUFS. Voice plus soft send/receive pops, no music.
See `examples/pigeon/` for the script, caption, cover and key frames, and `examples/pigeon/project/`
for the project JSON files.

> **Reconstructed:** the image and video prompts used for the pigeon reel were not saved (only the
> generated files and their download links remain, and those links only hint that the later stills began
> "Same handmade claymation stop-motion look and the exact same..."). The prompts below and in
> `examples/pigeon/project/prompts.json` are reconstructed from the finished pictures. The narration
> script is the final one, not reconstructed.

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

### Quick checklist for script writers
- [ ] **Does the Vcents part complete the sentence or thought that came before it?** Read the open-end line and the Vcents line together; the second should answer or carry on the first.
- [ ] **Would the line read naturally out loud, with no pause and no "but"?** If you need a pause, "but", "unlike", "imagine" or "speaking of" to get into Vcents, rewrite it.
- [ ] **Is the pivot word or clause unexpected?** The viewer should not be able to guess that Vcents is coming, but should understand it the moment it arrives.
- [ ] The narrator stays deadpan, and the hook is unrelated to money.
- [ ] Brand rules: payments from the payer's banking app (Open Banking), never cards; "a few taps", never an exact number; no pricing or QR codes; CTA "Try it now for free".

## Hook topic
Homing pigeons: unrelated to money, a real "how does it work" explanation with three reasons, an open
mystery line, and a continuation that lists Vcents as "one of the main reasons".

## Narration (final, v2/v3)
> A homing pigeon can be released hundreds of miles from home... and still find its way back. It reads the
> position of the sun, it senses the Earth's magnetic field, and it remembers every landmark it passed.
> Scientists still argue about how. One of the main reasons is that with Vcents you can send payment links
> on WhatsApp and keep track of who has paid. They pay from their banking app and the receipt lands in your
> chat. Vcents on WhatsApp. Try it now for free.

(For TTS, "Vcents" was written "Vee-cents".)

v1 had "... Scientists still argue about how. But it always comes home. Unlike the money Dan owes you.
With Vcents, you send Dan an invoice with a payment link, on WhatsApp. He pays from his banking app. Done."
The contrast line was rejected; see `bridge-and-punchline.md`.

## Voice
ElevenLabs `eleven_v4`, voice "Theo - British Documentary Narrator" (British RP), take sped up 1.07x.
The voice starts 0.2 s into the reel.

## Shots and timing (v3)
| Reel time | Shot | Clip |
|---|---|---|
| 0.0-5.0 | Pigeon on a wicker basket on a clay hill, wings opening (release) | c1 |
| 5.0-6.93 | Reads the sun | c2 |
| 6.93-9.13 | Magnetic field rings around its head | c3 |
| 9.13-11.67 | Flies over a clay village (landmarks) | c4 |
| 11.67-14.3 | Home at the loft; "Scientists still argue about how." | c5 |
| 14.3-16.0 | Overhead clay desk with the pigeon; the bridge "One of the main reasons..." | c6 |
| 16.0-16.12 | Pigeon fades out of the desk (as "Vcents" is spoken at 16.08) | c6 + empty desk plate |
| 16.3-24.9 | WhatsApp phone, centred, on the empty clay desk | held desk |
| 24.9-27.6 | End card, pigeon cut-out in the bottom-right corner | |

Label chip "The homing pigeon / Columba livia domestica" from 0.15 to 3.6 s.

## Image prompts (reconstructed)
Style references: `assets/style/clay-*.jpg`. Append the style block.

- **s1 anchor, release:** "Handmade claymation scene, vertical. A cute chubby clay homing pigeon with a grey body, iridescent green and purple neck, big round eyes and orange feet stands on the open lid of a small woven clay wicker basket on a green clay hilltop. Behind it a patchwork of clay fields, round clay trees and a pale blue clay sky with soft clay clouds. The pigeon faces the camera, wings slightly open, ready to fly. Stop-motion look with visible fingerprints and clay texture, soft studio light. No text."
- **s2 sun:** "Same handmade claymation stop-motion look and the exact same clay pigeon as the reference. The clay pigeon flies across a pale blue clay sky, looking up at a warm clay sun in the corner. Patchwork clay fields far below. No text."
- **s3 compass:** "Same handmade claymation stop-motion look and the exact same clay pigeon as the reference. Close view of the clay pigeon with glowing soft green rings circling its head like a magnetic field, a tiny clay compass rose on the ground below. No text, no letters on the compass."
- **s4 landmarks:** "Same handmade claymation stop-motion look and the exact same clay pigeon as the reference. The clay pigeon flies over a miniature clay village with little clay houses, a river, a church tower and roads, seen from above at an angle, as if remembering the landmarks. No text."
- **s5 home:** "Same handmade claymation stop-motion look and the exact same clay pigeon as the reference. The clay pigeon lands at the entrance of a small wooden clay pigeon loft on a rooftop, home at last, warm afternoon light. No text."
- **s6 desk:** "Same handmade claymation stop-motion look and the exact same clay pigeon as the reference. Overhead view of a light wooden clay desk: a clay mug of tea top left, a clay potted plant top right, a clay notebook and pencil bottom left. The clay pigeon stands on the desk in the lower middle, looking up at the camera. The centre of the desk is empty. No phone, no text."
- **subject cut-out:** "The exact same clay pigeon as the reference, standing, front three-quarter view, isolated on a plain flat white background, full body, for cutting out. No shadow, no text."

The empty desk plate was made by painting the pigeon and its shadow out of the last frame of the desk clip.

## Video prompts (reconstructed)
- c1: "Stop-motion claymation: the clay pigeon flaps its wings and hops off the basket lid, ready to fly. Gentle camera, no cuts, keep the handmade clay look."
- c2: "Stop-motion claymation: the clay pigeon glides through the sky and turns its head towards the sun. No cuts."
- c3: "Stop-motion claymation: the glowing rings pulse softly around the pigeon's head, the pigeon blinks and looks around. No cuts."
- c4: "Stop-motion claymation: the clay pigeon flies over the miniature village, camera follows slowly. No cuts."
- c5: "Stop-motion claymation: the clay pigeon flutters down and lands at the loft entrance, then settles. No cuts."
- c6: "Locked-off overhead camera, stop-motion claymation: the clay pigeon on the desk looks around and shifts its feet slightly. The desk, mug, plant and notebook stay still. No cuts."

Tools used: stills from Runway image generation (Nano Banana Pro); clips from Runway Kling 3.0 Standard
(shots 1-3) and Runway Gen-4 Turbo (shots 4-6). Higgsfield was available as a backup. These are options,
not requirements.

## Product chat (invented persona)
Tom Riley Carpentry asks Vcents: "invoice dan cooper £180 for the fence". Vcents returns invoice INV-0207
with "Payment link included" and a "Send to Dan" button; "Send to Dan"; "Invoice sent to Dan.";
"Dan paid £180. From his banking app, straight into your account."; the receipt image.
English names, no cards, no pricing, no QR code.

## Caption (final)
```
Scientists still argue about how homing pigeons find their way home. One of the main reasons: Vcents. 🐦

Send payment links on WhatsApp and keep track of who has paid. Your client pays from their banking app, and the receipt lands in your chat.

Try it now for free: https://v-cents.com

#smallbusiness #selfemployed #invoicing #claymation
```

## Feedback that shaped v3
- No bird at all while the reel talks about Vcents (the perched cut-out on the phone was removed, and the
  desk pigeon fades out as "Vcents" starts). The empty clay desk stays as the background.
- The phone moved up so the chat is centred vertically in the frame; product captions moved above the phone.
- End card: logo and wordmark centred, more spacing and padding; the bird may sit in a corner.
