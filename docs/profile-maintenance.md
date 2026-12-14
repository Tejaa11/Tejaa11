# Profile maintenance

`README.md` is the public profile. Its main copy, project descriptions, merged-contribution links, and bug-hunt answer remain native Markdown. The art supplies atmosphere; it does not stand in for project evidence.

## Workshop art

The user chose a mix of pixel art and anime. `assets/workshop/room.png` is an original illustration created with the built-in imagegen tool for this profile. Its complete prompt and provenance are in `assets/workshop/README.md`. The room is illustrative, rather than a photograph of Tejas or his actual room. No reference profile's art was copied.

The active hero is `assets/workshop/room-typing.gif`, a 48-frame, 4.8-second infinite loop. The hands and upper body use separate timing over a fixed room. The original background and six typing poses from the built-in image generator are in `assets/workshop/typing/`, alongside the prompts and export instructions. Run `scripts/build_typing_gif.cjs` locally with resvg and FFmpeg to rebuild the GIF and its reduced-motion fallback, `room-typing-still.png`. The daily workflow uses the committed files.

Run `python3 scripts/build_workshop.py` to reproduce the previous animated SVG and Field Notes console example. The original source PNG and previous SVG remain available for compatibility. The SVG's own reduced-motion rules still hide its motion layers. Both the GIF and SVG are self-contained; neither fetches external image layers. Use a new filename or URL version for future hero updates so readers get the changed animation.

`field-notes-output.txt` is the exact output of the public sample command documented beside it. If the project changes, rerun that command before updating the console illustration. Do not invent a model response or alter counts and citations for presentation.

Official technology logos are vendored from Devicon commit `32fe1d3b3f36ad11f90ab94f7db59738139c2bf6`. Preserve `assets/icons/LICENSE`. The unused older hero, project-header, badge SVGs, `scripts/build_assets.py`, and `terminal.svg` remain for compatibility; the new README does not reference them.

## Dynamic images

**Update Profile Assets** (`.github/workflows/snake.yml`) runs daily at 00:17 UTC (05:47 IST), on main pushes, on pull requests, and manually. It generates ten SVGs:

- Light/dark contribution snakes.
- Light/dark public GitHub stats and language cards.
- Light/dark night trains, visible in the README.
- Light/dark isometric calendars, retained for compatibility.

The night train uses GitHub's actual contribution calendar: one building per returned week, a window per reported day, and a lit window when the daily count is greater than zero. Building height uses the square root of that week's contribution count; this scale is labeled in the SVG. Animation is decorative and does not encode extra activity. Reduced-motion readers see a stationary train.

`scripts/build_calendar.py` accepts JSON and has no network access. The workflow fetches data with GitHub CLI and the automatic `GITHUB_TOKEN`. To render locally:

```sh
gh api graphql -f query='query($login: String!) { user(login: $login) { login contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { contributionCount date weekday } } } } } }' -f login=Tejaa11 > /tmp/calendar.json
python3 scripts/build_calendar.py /tmp/calendar.json
python3 -m unittest discover -s tests -v
```

Every generated SVG and static SVG must validate before publishing. The workflow also checks that the workshop assets rebuild without a diff. Pull requests create a `profile-assets` artifact for review and skip publishing. Failed generation leaves the previous published images intact.

Only successful main runs publish to the existing `output` branch. Publishing stages the ten named files and uses a normal Git push, preserving history and unrelated files. Generation has read-only access and no persisted Git credentials. Publishing alone has `contents: write`. Direct actions and the stats renderer remain pinned. No new secrets or external hosting are required.

When adding a new dynamic image, publish the reviewed asset before switching the main README to it. Use a new URL version parameter for newly introduced images or major visual changes to avoid cached 404s. To refresh normally, use **Actions → Update Profile Assets → Run workflow → main** and check both jobs. Diagnose a publishing 403 against branch and repository policies before changing permissions.

## Evidence and links

The four upstream PRs were verified as merged and authored by Tejaa11. Describe their actual changes; do not imply ownership of the parent projects or invent performance claims. The bug hunt illustrates the SNAGLINE timestamp fix: Python booleans are integers, and strict input handling must reject invalid or non-finite timestamps before state changes.

VIGIL and LifeLens are team projects. The stated LifeLens placement and NEX-CELL role come from the existing profile. Scan Notes and Field Notes are learning projects whose READMEs document assistance and limitations. Pranati, Stockroom, and Student Admin Dashboard remain in progress.

During this redesign's browser audit, VIGIL's frontend loaded but its sensor stream was offline, and LifeLens required sign-in. The README therefore leads with code and recorded-demo links rather than presenting either site as an ungated working live demo. Recheck actual app behavior, rather than HTTP status alone, before restoring live-demo calls to action.

## Design references

Research informed the direction and implementation choices; text and art were not copied:

- [Rishav Raj](https://github.com/rishav-raj-genx): anime/pixel environment and motion, the user's reference.
- [fnky](https://github.com/fnky/fnky): a committed retro-web identity.
- [Tim Burgan](https://github.com/timburgan/timburgan): an interactive element with an actual purpose.
- [Jessica Lim](https://github.com/JessicaLim8): a visitor-facing interaction within GitHub's native format.
- [Awesome GitHub Profile README](https://github.com/abhisheknaiidu/awesome-github-profile-readme): broader examples and categories.
