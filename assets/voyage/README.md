# Grand Line artwork

The built-in imagegen tool generated the scenery for this profile. FFmpeg exported the horizon as a 600 × 200 indexed PNG with area sampling and a 256-color palette. The daily renderer embeds that local image. The ship, hat, fruit and lettering in `scripts/voyage_art.py` are original pixel patterns. CSS moves the ship and sets it at anchor when reduced motion is enabled.

## Horizon prompt

```text
A panoramic video game background plate, extremely wide aspect ratio 5:1 or as wide as possible. Pixel art open ocean at twilight in an original swashbuckling anime pirate adventure. Camera is SIDE VIEW, perpendicular to horizon, for a side-scrolling game with a sailing ship to be added later. NO SHIP, NO characters, no icons, no words, no UI. Expert 16-bit Japanese pixel art with chunky block clusters and inky outlines. Gorgeous colorful vista of the Grand Line island chain with fantastical terraced rocky islands and a palm tree or two, tiny warm yellow window lights in distant stacked houses, tall red and white lighthouse glowing on far right. The islands are mostly clustered near left and right edges. In the CENTER vast OPEN dark midnight-blue sky, pale gold crescent moon and stars, wispy luminous pink edged low clouds, bands of violet and coral pink near horizon. Sapphire, ultramarine and mint turquoise, warm gold fireflies and sparkling pixel glints, magical adventure. Reflections on water. Horizon line at 65% from top. Absolutely NOTHING in the foreground, lower 35% is all unobstructed ocean waves. Graphic clean and readable bright illustration, bold shapes. No ship, no sails, no boat, no foreground land, no frame. Extra wide cinematic pixel art landscape.
```

## Project illustrations

Run `python3 scripts/build_projects.py` from the repository root to rebuild the four linked SVGs and heading icons. Each file embeds its artwork and CSS. The titles stay fixed and the browser's reduced-motion setting disables all motion. Port names are One Piece references. Each project keeps its own name, description and repository link in Markdown.

`scripts/port_motion.py` builds the animated layers. VIGIL uses `viaduct.png` and the transparent `express.png` with moving wheels, linkage and steam. LifeLens uses `glass.png` with the needle drawn separately so it can turn. The built-in imagegen tool provided these layers, which FFmpeg exported as indexed PNGs. The original VIGIL and LifeLens backgrounds remain as references. Scan Notes and Field Notes use their original backgrounds with a page scan, flying birds and water ripples.

## Original project atlas

The built-in imagegen tool generated a single atlas. FFmpeg exported the four rows as individual 520 × 128 indexed PNG layers using area sampling and a 256-color palette per scene.

```text
Create a production-ready square BACKGROUND ATLAS for a lavish 16-bit anime pirate RPG, composed of exactly FOUR equal thin panoramic horizontal pixel art scenes stacked vertically, edge to edge without borders. The square is divided at exactly 25%, 50% and 75% height. All four scenes are four times as wide as tall. Each scene fills its entire band. No dividers, gaps, panels or writing. Each row is an independent beautiful short cinematic scene from a One Piece inspired seafaring game. Expert hand-crafted vintage Japanese pixel art. Vivid luminous colors against inky midnight navy. True chunky square pixel clusters, crisp highlights and stair-stepped edges like a 480x480 pixel canvas scaled by nearest neighbor. No blur. Left third of EVERY strip is just shadowy atmospheric background, reserve for later typesetting. Place the prominent detailed hero subject of every strip precisely 70% from left (right-of-center), centered vertically and SMALL ENOUGH TO FIT the MIDDLE 70% OF ITS STRIP. No lettering, glyphs, text, watermark or signs.
Row 1 only (top quarter): dramatic steam-powered SEA TRAIN approaching left along an elevated curving track just above the waves under a full moon. Portrait of a chunky red and black retro steam locomotive, glowing amber headlamp and lit carriage windows, billowing white smoke, rich ultramarine ocean and sky. Cliff and distant warm harbor town in background.
Row 2 only (second quarter): closeup still life of a navigator's desk, LARGE round glass dome LOG POSE with bright red floating compass needle on a gold and brass base over a curled island map and tiny burning lantern, blue sea through ship window behind, glowing sunset amber and ruby palette.
Row 3 only (third quarter): floating archive aboard a ship at night, a large open enchanted book floating with glowing turquoise pages, bright cyan scanner-like rays, curled parchment scrolls and drifting loose papers, crowded shelves in shadow and porthole in background. Rich teal, mint and navy.
Row 4 only (bottom quarter): white egret bird in profile, long curved neck and black bill, wading among lush green tropical mangrove leaves on a tranquil island at pink and purple sunset, orange sun reflecting on the waves, distant sailing boat silhouette, warm sky and emerald leaves.
Each band one unique ultra wide background. No people, no human characters or faces. Image is the full 4-row square sprite sheet.
```
