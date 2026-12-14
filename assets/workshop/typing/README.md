# Typing animation source and prompts

The built-in imagegen tool edited the original room into `background.png` and drew the six transparent typing poses in `poses.png`. These selected generated assets are preserved unchanged. The atlas is a 2-column × 3-row grid of 512px square cells. No art from the reference profile was copied.

`scripts/build_typing_gif.cjs` assembles the poses over the room and adds rain, a passing train, steam and monitor light. The 868 × 350 GIF loops every 4.8 seconds, with 48 frames at 10 fps. The hands type in short bursts while the head and shoulders move more slowly. Masks keep the chair, legs and far end of the keyboard fixed. A shared palette lets the encoder reuse unchanged pixels between frames.

To regenerate the GIF locally, run these commands from the repository root.

```sh
npm install --prefix /tmp/workshop-render --no-audit --no-fund @resvg/resvg-js@2.6.2
NODE_PATH=/tmp/workshop-render/node_modules node scripts/build_typing_gif.cjs
```

The export used FFmpeg 9.1 on PATH. The renderer also saves `../room-typing-still.png` for readers who request reduced motion. The original `../room.png` and previous SVG remain available for compatibility.

## Background edit prompt

```text
Edit target: the attached original pixel/anime workshop room.
Primary request: create a clean, empty background plate for a layered typing animation. Remove ONLY the seated student, his headphones, all his clothing and body, the entire wooden chair with its plaid blanket, and the keyboard he is using. Reconstruct the small areas behind them: continue the wooden desk, space below the desk, floor and rug. Keep both monitors, the lamp, Chopper figurine, coffee mugs, books, window, train, cat, plants, bag, shelving, posters, lighting, colors, and every other object exactly as in the reference.
The camera and room geometry must stay perfectly locked. Preserve the exact original 1984 by 800 panoramic canvas and object placement, with no crop, zoom, perspective shift, new objects or added people. Preserve the original hard pixel-art clusters and anime background mood. This is a clean plate, not a redesign. Opaque image, no text or labels.
```

## Typing pose prompt

```text
Use case: identity-preserve animation sprite sheet.
Reference image: original Choppa's Workshop room. Use it ONLY for the seated student's identity, clothing, chair, keyboard, pixel-art style, viewing angle, scale, and warm light.
Create exactly SIX closely registered sequential keyframes of this SAME student typing, on a truly transparent background, arranged in a strict 2-column by 3-row grid. Each grid cell is square and equal sized. Suggested canvas 1024x1536, six 512x512 cells. No gutters, dividers, numbers, labels, or shadows outside the cutout.
In EVERY cell show the same black-haired student in black over-ear headphones and dark oversized hoodie, viewed from behind in the same slight three-quarter angle facing right. Include the wooden chair with the same plaid blanket, his seated trousers, his forearms and both hands actively typing on the same narrow keyboard extending to his right. The cutout includes only student + chair + keyboard; no desk, no monitor, no lamp, no room. Reproduce the original student's recognizable silhouette and restrained hand-crafted anime/pixel cluster rendering. Keep the original warm amber rim light and blue shadows. Hard pixel edges; not vector, not chibi, not 3D.
Registration: the chair and keyboard MUST remain exactly the same size, angle, shape, and location relative to each cell across all six frames. Center each seated figure in its cell. Chair feet meet the same baseline 20 pixels above the cell bottom. Keep 20 pixels clear around all edges. Never crop the head, hands, keyboard, or chair. Every cell contains one complete cutout, same scale. The student remains seated; the hips never move. Animate the body, not the camera.
Frame sequence, row-major (top left, top right, middle left, middle right, bottom left, bottom right): 1 relaxed typing neutral head; 2 right fingers press keys, left fingers lift slightly, head dips a few pixels; 3 left fingers press and right fingers lift, shoulders lean forward a few pixels; 4 right fingers press, head rises slightly; 5 left fingers press, head tilts very slightly right; 6 hands return close to frame 1, head nearly neutral. Small believable differences, maximum 2-3 degrees of head angle, no major gestures. This is a seamless looping anime typing cycle. Facial detail stays hidden.
Highest priorities: complete transparent cutouts, exact six-frame grid, same character and registration, visible alternating finger/wrist movement. No new objects, no third hand, no floating limbs, no text. Transparency everywhere except these six sprites.
```
