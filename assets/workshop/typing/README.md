# Typing animation source and prompts

The built-in imagegen tool edited the original room into `background.png` and drew the six transparent typing poses in `poses.png`. These selected generated assets are preserved unchanged. The atlas is a 2-column × 3-row grid of 512px square cells. No art from the reference profile was copied.

`scripts/build_typing_gif.cjs` places the student in `pixel-background.png`, a harbor version of `background.png` made with the built-in imagegen tool. The hands type in short bursts while the head and shoulders move more slowly. Masks keep the chair, legs and far end of the keyboard fixed. The train follows points along the new viaduct. The lighthouse, rain, steam, screen light and glint on the Devil Fruit share a 48-frame cycle at 10 fps.

The renderer composites at 434 × 175 pixels. FFmpeg doubles the result with nearest-neighbor scaling and applies a shared 128-color palette. The resulting 868 × 350 GIF loops every 4.8 seconds.

To regenerate the GIF locally, run these commands from the repository root.

```sh
npm install --prefix /tmp/workshop-render --no-audit --no-fund @resvg/resvg-js@2.6.2
NODE_PATH=/tmp/workshop-render/node_modules node scripts/build_typing_gif.cjs
```

The export used FFmpeg 9.1 on PATH. The renderer saves `../room-pixel.gif` and extracts its first frame as `../room-pixel-still.png` for readers who request reduced motion. The original room, SVG and earlier GIF remain available.

## Harbor background edit prompt

Input image: `background.png`

```text
Repaint this exact empty panoramic attic room background for a pixel art game's animated scene. Keep 2.5:1 extra wide framing, camera and coordinates. Make it gorgeous, deliberately chunky 16-bit Japanese pixel art with fat square pixel clusters on a 430 x 174 grid enlarged with nearest neighbor, every contour stair-stepped, sharp hand-placed highlights, dark ink outlines, no airbrush or tiny texture. Rich indigo and cobalt rainy blue shadows mixed with glowing warm honey, crisp ruby reds, turquoise. Make this the coziest late night coder's room of a One Piece superfan. Add a handful of BIG beautifully designed readable One Piece props. On the books on the left trunk at the base of the window put a large golden yellow woven straw hat with a broad bright red ribbon around its crown, resting at a jaunty angle. Keep a mug next to that. Above the little beige CRT replace train poster with a large black cloth pennant featuring a simple white grinning pirate skull in a yellow red-band straw hat over crossed bones. Replace the diagram beside it with pinned old parchment sea chart with small islands, compass rose, a red dashed voyage and X. Replace the small figurine in front of right monitor with a luminous rich purple round spiral-pattern Devil Fruit with plump swirl markings and a curly green stem on a small gold stand. A couple of tangerines with leaves and a brass glass Log Pose compass on right bookshelf. Out the window make a dreamy midnight blue seaside town with warm lit windows, moon behind clouds, a distant sailing ship with ivory sails in harbor, and keep curving elevated railway tracks exactly in place but with NO train (train added in animation). Light rain only. Keep sleeping cat, books, map, plants, lamp, dark teal code screens, backpack, wood furniture and charm. Essential: keep window glass, desktop surface at 62% height, both screens, lamp, cups and room geometry at same positions as source. Leave an empty seating space in front of the desk. No people, no characters, no chair, no keyboard, no text or labels or borders. Edge-to-edge detailed yet legible pixel art.
```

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

## Day and sunset

Pass `--scene day` or `--scene sunset` to the same Node command for the other two loops and their matching stills. The default is `--scene night`. The two lighter scenes use gulls in place of the nighttime rain. FFmpeg exported the built-in imagegen edits of `pixel-background.png` at 992 × 400 with area sampling. Their source layers are `day.png` and `sunset.png`.

### Day prompt

```text
Edit ONLY time of day, lighting and weather on this exact ultra-wide 2.5:1 pixel art game background. This is an animation background. Camera completely locked, preserve every object, framing and window, exactly the original positions, dimensions and size of all details. Especially the curving train tracks, mug, both monitors, desk surface, stem and purple fruit. Keep same cat, flag, hat, chart, books and ship, no train, no people, no keyboard, no chair. Keep empty seating area. Preserve crisp, charming 16-bit Japanese anime pixel art with bold chunky stair-stepped pixel clusters, no blurring, no text overlays, absolutely no change to composition. Remove rain and moon. Turn it into a fresh bright blue-sky tropical MORNING. Brilliant sunlit turquoise harbor, white fluffy cumulus clouds, warm cheerful crisp daylight illuminating the room from the left, dappled pale gold morning sun coming through ivy and falling across floor and backpack. Beautiful vivid blues and greens. Interior rich and saturated, sunlight and blue shadows.
```

### Sunset prompt

```text
Edit ONLY time of day, lighting and weather on this exact ultra-wide 2.5:1 pixel art game background. This is an animation background. Camera completely locked, preserve every object, framing and window, exactly the original positions, dimensions and size of all details. Especially the curving train tracks, mug, both monitors, desk surface, stem and purple fruit. Keep same cat, flag, hat, chart, books and ship, no train, no people, no keyboard, no chair. Keep empty seating area. Preserve crisp, charming 16-bit Japanese anime pixel art with bold chunky stair-stepped pixel clusters, no blurring, no text overlays, absolutely no change to composition. Remove rain and moon. Turn it into a breathtaking tropical SUNSET over the harbor, sun a peach disc low just above water, radiant orange light and gilded reflections on the waves. Rose pink and coral clouds flaring against rich violet sky, warm amber streaks of sunlight spilling from the window across the room, deep indigo shadows and red gold highlights. A vivid dreamy anime evening.
```
