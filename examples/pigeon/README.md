# Example: the clay homing pigeon reel (approved v3)

Final reel: 27.6 s, 1080x1920, 30 fps, H.264/AAC, -14.1 LUFS integrated. Voice plus soft send/receive
pops, no music. The MP4 is not stored here to keep the kit small.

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

| File | What it is |
|---|---|
| `script-pigeon-clay.txt` | Final narration, with word start times. |
| `caption-pigeon-clay.txt` | Final Instagram caption. |
| `cover-pigeon-clay.jpg` | Cover (scaled to 540x960; the original is 1080x1920). |
| `frames/*.jpg` | Key frames from the approved reel (540x960). |
| `project/*.json` | Project settings for the kit scripts: `project.json`, `prompts.json`, `timeline.json`, `overlays.json`. |

Key frames:
- t7.5: explainer, magnetic field shot, documentary label gone, captions low-middle.
- t14.7: bridge on the overhead desk, the pigeon still there, caption "ONE OF THE".
- t18.6: product part, phone chat centred, no pigeon, captions above the phone.
- t23.5: receipt in the chat.
- t26.5: end card, logo and text centred, pigeon in the bottom-right corner.

## Rebuilding it
The source media (clay stills, clips, the prepared voiceover, word timings, empty-desk plate, mask,
pigeon cut-out and receipt) is not included. With those files in `img/`, `vid/` and `vo/` of a project
copied from `project/`, the kit rebuilds the reel:

```bash
python scripts/build_background.py projects/pigeon
python scripts/build_overlay.py projects/pigeon
python scripts/render_overlay.py projects/pigeon
python scripts/mix_audio.py projects/pigeon
python scripts/assemble.py projects/pigeon --version v1
python scripts/make_cover.py projects/pigeon
```

Checked with the original media: the caption chunks are identical to the approved edit, and frames
match the approved v3 reel closely (mean pixel difference about 0.2-2.5 of 255; small shifts come from
rescaling and re-encoding). The kit's send/receive pops are the shared overlay kit's blips, quieter and a
few hundredths of a second earlier than the pigeon's original pops; set `"sfx_gain"` in overlays.json
`"mix"` to taste. The cover uses the background frame at 1.0 s, so the pigeon's pose can differ from the
original cover.
