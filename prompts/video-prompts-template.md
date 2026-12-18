# Video prompt templates (image-to-video)

Animate each still into a clip of about 5 s, vertical 9:16, no audio. Save as `vid/<name>.mp4`.
Real motion only: never add shake to a still.

| Clip | Motion |
|---|---|
| c1 hook | "Stop-motion claymation: <subject begins the action, e.g. flaps its wings and hops off>. Gentle camera, no cuts, keep the handmade clay look." |
| c2..c5 explanation | "Stop-motion claymation: <small clear movement that shows the reason>. No cuts." |
| c_approach | Punchline bridge, **recommended** (orca v2) | "Stop-motion claymation animation. The handmade clay <subject> moves steadily forward, straight toward the camera, growing gradually larger in frame as it approaches, <natural movement, e.g. gentle fin and tail undulation>, <setting> moving gently. Smooth continuous forward approach, camera steady, the <subject> keeps its exact shape and face, no morphing, no jitter, no text." |
| c6 desk | Optional alternative (pigeon): overhead desk with the figurine | "Locked-off overhead camera, stop-motion claymation: the <subject> on the desk looks around and shifts slightly. The desk and props stay still. No cuts." |

The empty desk is a still in the recommended transition, so it is not animated.

Tips
- Keep the camera locked or gently moving; fast moves make clay look like video.
- Check a strip of frames: subjects can drift or morph after a few seconds. Use only the clean part
  (`"use_until"` in timeline.json) and hold the last good frame.
- Approach clip: check a strip of frames across the part used in the bridge; the subject should grow
  steadily toward the camera and keep its face and shape.
- Optional pigeon-style desk clip: it should end with the subject still on the desk, so the empty-desk
  plate matches.
