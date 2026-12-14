# Workshop artwork and demo provenance

The room illustration was created for this profile with the built-in imagegen tool, combining the user's chosen pixel-art and anime directions. `room.png` is preserved unchanged. The active hero is `room-typing.gif`: six drawn typing poses, including hand and head movement, assembled over a fixed room with rain, steam, train, and monitor light. Its source images, full edit prompts, and export steps are in [typing/README.md](typing/README.md). Reduced-motion readers get the matching `room-typing-still.png`.

`scripts/build_workshop.py` still builds the previous animated SVG and the Field Notes example. The SVG remains available for compatibility, but the public README now uses the actual GIF.

The Chopper detail connects to Tejas's existing avatar and nickname. The scene is illustrative, rather than a photograph of Tejas or his actual room. No other profile's art was copied.

`field-notes-output.txt` was captured by running the public GenAI-06 sample with Python 3.14, pypdf 6.21.4, and openpyxl 3.1.5. The rendered console preserves the exact output and identifies keyword retrieval. Reproduce it in that repository with:

```sh
python assistant.py -q 'How many little egrets were observed at Heron Bend?'
```

## Final image prompt

```text
Use case: stylized-concept
Asset type: original wide hero illustration for Tejas Dadhich's GitHub profile, called Choppa's Workshop.
Primary request: combine nostalgic anime background composition with meticulous pixel art. A quietly inhabited late-night student's programming workshop, intimate and memorable, not a template or an AI product landing page.
Scene: a wide side-on view into an attic room during monsoon rain. A large rain-streaked window on the left shows a dense Indian city at blue hour, a suburban railway curving toward the distance and a tiny passing train. Inside, a student seen from behind in a dark oversized hoodie is seated at a well-used desk on the right, absorbed in a small warm green CRT and a second modern screen. Screens contain only abstract tiny code lines, a railway schematic, and a small leaf silhouette. Beside the keyboard is a tiny Tony Tony Chopper figurine with pink hat and antlers, a subtle personal detail, not the dominant subject. One desk lamp, tangled cables, stacked books and loose notes, a small plant reaching toward the window, a backpack on the floor. A few small warm apartment windows contrast with wet blue exterior.
Style: crafted old-school pixel art with deliberate pixel clusters, clean hard pixel edges, restrained dithering, limited 24-32-color palette. Looks like a carefully art-directed background from a 1990s Japanese adventure game. Rich environmental storytelling and moody anime cinematography. Deep ink/navy, desaturated teal, warm muted amber and a small dusty pink accent. Natural lived-in asymmetry and texture.
Composition: panoramic approximately 2.5:1. The window and wet city occupy the left third, the student and desk the center/right, shelves and a warm lamp near the far right. Show the whole room rather than a close-up. Keep all essential detail within the central 80 percent so the image survives mobile scaling. No text area, no overlaid headings.
Lighting: warm lamp pools on paper and wood; cool rain light from the window. Cozy, focused, slightly melancholic; not saturated neon cyberpunk.
Constraints: one coherent scene, one seated student, no floating dashboards, no decorative UI cards, no rounded interface containers, no logos, no watermarks, no slogans, no legible text, no smooth vector illustration, no photorealism, no 3D render, no blurry pixel filter. Illustration only, edge to edge.
```
