# Profile maintenance

`README.md` is the public profile. Its main copy, project descriptions, merged-contribution links, and bug-hunt answer remain native Markdown. The art supplies atmosphere; it does not stand in for project evidence.

## Workshop art

The four project illustrations link to the same repositories as their text links. Run `python3 scripts/build_projects.py` to rebuild the banners and the icons on the section headings. The [voyage art notes](../assets/voyage/README.md) document the source layers. The Grand Line calendar and both stats cards are visible by default. The original night train and snake are in the Below deck disclosure.

The user chose a mix of pixel art and anime. `assets/workshop/room.png` is an original illustration created with the built-in imagegen tool for this profile. Its complete prompt and provenance are in `assets/workshop/README.md`. The room is illustrative, rather than a photograph of Tejas or his actual room. No reference profile's art was copied.

The workshop has day, sunset and rainy night versions. Each is a 48-frame, 4.8-second infinite loop. The hands and upper body move on separate timings. The [animation notes](../assets/workshop/typing/README.md) document the harbor background, six poses and export commands. Run `scripts/build_typing_gif.cjs` locally with resvg and FFmpeg to rebuild the GIF and its reduced-motion fallback, the matching first-frame PNG. The daily workflow uses the committed files.

Run `python3 scripts/build_workshop.py` to reproduce the previous animated SVG and Field Notes console example. The original source PNG and previous SVG remain available for compatibility. The SVG's own reduced-motion rules still hide its motion layers. Both the GIF and SVG are self-contained; neither fetches external image layers. Use a new filename or URL version for future hero updates so readers get the changed animation.

`field-notes-output.txt` is the exact output of the public sample command documented beside it. If the project changes, rerun that command before updating the console illustration. Do not invent a model response or alter counts and citations for presentation.

Official technology logos are vendored from Devicon commit `32fe1d3b3f36ad11f90ab94f7db59738139c2bf6`. Preserve `assets/icons/LICENSE`. The unused older hero, project-header, badge SVGs, `scripts/build_assets.py`, and `terminal.svg` remain for compatibility; the new README does not reference them.

## Dynamic images

**Update Profile Assets** (`.github/workflows/snake.yml`) runs at 06:07, 17:07 and 20:07 IST, on main pushes, on pull requests, and manually. The afternoon and evening schedules only run the harbor edition. Other triggers also generate thirteen stats and contribution SVGs.

- `grand-line.svg`, `crew-log.svg` and `languages.svg` share a dark ocean palette across both GitHub themes.
- Light/dark contribution snakes.
- Light/dark public GitHub stats and language cards.
- Light/dark night trains.
- Light/dark isometric calendars, retained for compatibility.

`scripts/build_voyage.py` renders the Grand Line chart from the same calendar JSON. A tile represents one reported day, with Sunday at the top. Missing days in partial weeks stay blank. The five colors represent 0, 1–2, 3–5, 6–9 and 10+ contributions. The ship is decorative. The stats and language cards read the dark SVGs emitted by the pinned stats action. Missing fields or malformed values stop publication. Repository counts refer to repositories contributed to over the past year. See [art notes](../assets/voyage/README.md) for sources.

The harbor edition job reads public GitHub data with `scripts/gazette.graphql` and uses `scripts/build_edition.py` to produce `gazette.svg`, `harbor.gif` and `harbor-still.png`. The clock uses Asia/Kolkata at generation time. Day starts at 06:00, sunset at 17:00 and rainy night at 20:00. Readers share the same edition. Scheduling delays and caching can delay display changes.

The paper selects two recent upstream merges by merge date from twelve recently updated public merged PRs, and two projects from the eight most recently pushed public repositories owned by the profile. It excludes archived repositories, forks and the profile itself. The GraphQL response stays in runner temporary storage. A failed edition leaves the previous published files in place.

The night train uses GitHub's actual contribution calendar: one building per returned week, a window per reported day, and a lit window when the daily count is greater than zero. Building height uses the square root of that week's contribution count; this scale is labeled in the SVG. Animation is decorative and does not encode extra activity. Reduced-motion readers see a stationary train.

`scripts/build_calendar.py` accepts JSON and has no network access. The workflow fetches data with GitHub CLI and the automatic `GITHUB_TOKEN`. To render locally:

```sh
gh api graphql -f query='query($login: String!) { user(login: $login) { login contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { contributionCount date weekday } } } } } }' -f login=Tejaa11 > /tmp/calendar.json
python3 scripts/build_calendar.py /tmp/calendar.json
# With github-stats.svg and top-languages-dark.svg from the Actions artifact in dist/
python3 scripts/build_voyage.py /tmp/calendar.json
python3 -m unittest discover -s tests -v
```

Every generated SVG and static SVG must validate before publishing. The workflow also checks that the workshop assets rebuild without a diff. Pull requests create the `profile-assets` and `harbor-edition` artifacts for review and skip publishing. Failed generation leaves the previous published images intact.

Only successful main runs publish to the existing `output` branch. Publishing stages the three edition files and any refreshed stats files and uses a normal Git push, preserving history and unrelated files. Generation has read-only access and no persisted Git credentials. Publishing alone has `contents: write`. Direct actions and the stats renderer remain pinned. No new secrets or external hosting are required.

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
