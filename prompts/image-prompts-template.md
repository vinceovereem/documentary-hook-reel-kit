# Image prompt templates

Append `style-block.md` to every prompt. Vertical 9:16. Save as `img/<name>.png`.

| Name | Shot | Template |
|---|---|---|
| s1 (anchor) | Hook: the subject in its setting, first frame | "Handmade claymation scene, vertical. <Subject, described in detail: colours, size, features> <setting>. <pose that sets up the story>. Stop-motion look with visible fingerprints and clay texture, soft studio light. No text." |
| s2..s4 | One shot per reason in the explanation | "Same handmade claymation stop-motion look and the exact same <subject> as the reference. <subject doing / showing reason N>. No text." |
| s5 | End of the explanation / open line | "Same handmade claymation stop-motion look and the exact same <subject> as the reference. <subject at the end of its journey>. No text." |
| s5_approach | Punchline bridge, **recommended** (orca v2): the subject comes toward the camera | "Same handmade claymation stop-motion look and the exact same <subject> as the reference. Front-facing or three-quarter front shot of the clay <subject> moving directly toward the camera through <its setting, e.g. sculpted deep blue-teal clay ocean waves and tiny clay bubbles>, dramatic documentary lighting. Leave the lower third calmer for the captions, so they never cover its face. No text, no letters. Frame filled edge to edge." |
| empty desk | Product background, **recommended**: the empty overhead clay desk | "Same handmade claymation stop-motion look as the reference. Overhead view of a light wooden clay desk: <2-3 clay props in the corners>. There is no <subject> on the desk. The centre of the desk is empty and clear. No phone, no text." Use the anchor as the reference. Check that no subject and no shadow of it is left anywhere on the desk. |
| s6 | Optional alternative (pigeon): overhead desk with the subject for the bridge | "Same handmade claymation stop-motion look and the exact same <subject> as the reference. Overhead view of a light wooden clay desk: <2-3 clay props in the corners>. The <subject> stands on the desk in the lower middle, looking up at the camera. The centre of the desk is empty. No phone, no text." |
| empty desk (pigeon style) | Product background without the figurine | Same as s6 but "There is no <subject> on the desk." Use s6 as the reference. Or paint the subject and its shadow out of the last frame of the desk clip. |
| subject_cutout | End card corner character | "The exact same clay <subject> as the reference, standing, front three-quarter view, isolated on a plain flat white background, full body, for cutting out. No shadow, no text." Remove the background to get a transparent PNG. |

References: s1 with `"refs": ["style"]`; all others with `"refs": ["anchor", "style"]`.
Check every image: same subject, same clay look, no text, frame filled.

With the recommended transition you only need the approach still and one clean `empty_desk.png`; the
desk-with-figurine still (s6) and its mask are only for the optional pigeon-style `remove_subject` fade.
