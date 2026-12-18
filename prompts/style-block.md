# Style block (append to every image prompt)

The pigeon reel's image prompts were not saved. The block below is **reconstructed** from the finished
stills: it describes the look that was approved. Paste it after every scene prompt, and give the model
the style references in `assets/style/` (stills from the approved pigeon reel) plus, for every scene
after the first, the anchor image.

> Art style: handmade claymation stop-motion look, like a miniature set built from modelling clay. Every object, animal and surface is sculpted clay with visible fingerprints, soft thumb marks and slight handmade irregularities. Soft rounded shapes, matte clay surfaces, gentle studio lighting with soft shadows. Warm, friendly, slightly comic tone, like a nature documentary made of clay. No text, no letters, no numbers, no logos, no watermark anywhere. Vertical 9:16; the scene fills the whole frame edge to edge with no border or empty margins.

## Consistency rules
- **Anchor first.** Generate the opening shot (the hook subject in its setting) first, make 2 variants if
  you can, and pick the best. Every later scene uses the anchor as a reference image so the subject
  keeps the same colours, proportions and face.
- Repeat "Same handmade claymation stop-motion look and the exact same <subject> as the reference" at the
  start of every later prompt.
- Keep one palette across the reel: soft clay greens, warm wood, pale blue sky, cream desk.
- No text in pictures. Image models still write words sometimes (signs, compass letters, labels); check
  and crop or regenerate.

## Composition rules
- The hook subject is clearly visible and in focus in the first frame.
- Leave the middle of the frame readable for captions: during the explainer captions sit low-middle
  (around y 1330), so keep that area calm or low-contrast.
- **Bridge shot, recommended (orca v2):** an approach or close-up shot of the hook subject coming toward
  the camera. Keep the subject in the upper-middle of the frame and the area below it calm, because the
  captions sit low-middle (around y 1330) and must never cover its face.
- **Bridge shot, optional alternative (pigeon):** the overhead desk (or table) shot with a clay figurine
  of the subject. Keep the centre of the desk empty, because captions sit there (around y 760) and then
  the phone covers the middle.
- **Product background:** the overhead clay desk, empty, with no subject and no shadow of it. In the
  recommended transition the reel hard-cuts to it on the word "Vcents". In the pigeon-style transition the
  figurine is faded out with `remove_subject`, which needs this plate. The subject must not appear while
  the reel talks about Vcents. See SKILL.md, "Punchline visual transition".
- Every scene fills the frame edge to edge.
