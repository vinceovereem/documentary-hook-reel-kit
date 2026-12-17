# Video prompt templates (image-to-video)

Animate each still into a clip of about 5 s, vertical 9:16, no audio. Save as `vid/<name>.mp4`.
Real motion only: never add shake to a still.

| Clip | Motion |
|---|---|
| c1 hook | "Stop-motion claymation: <subject begins the action, e.g. flaps its wings and hops off>. Gentle camera, no cuts, keep the handmade clay look." |
| c2..c5 explanation | "Stop-motion claymation: <small clear movement that shows the reason>. No cuts." |
| c6 desk | "Locked-off overhead camera, stop-motion claymation: the <subject> on the desk looks around and shifts slightly. The desk and props stay still. No cuts." |

Tips
- Keep the camera locked or gently moving; fast moves make clay look like video.
- Check a strip of frames: subjects can drift or morph after a few seconds. Use only the clean part
  (`"use_until"` in timeline.json) and hold the last good frame.
- The desk clip should end with the subject still on the desk, so the empty-desk plate matches.
