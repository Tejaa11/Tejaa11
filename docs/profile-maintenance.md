# Profile maintenance

`README.md` is the public profile. Project descriptions stay in Markdown so they remain selectable and readable if an image is unavailable.

## Visual assets

Run `python3 scripts/build_assets.py` to rebuild the original SVG headers, project illustrations, and technology/contact badges in `assets/`. This uses only Python's standard library. The desktop and mobile headers each have light/dark versions; README picture sources select the appropriate one. Header motion respects reduced-motion preferences. The previous `terminal.svg` remains available for existing links.

Edit colors in `PALETTES`, project illustration titles in `PROJECTS`, and badge labels in `BADGES` inside `scripts/build_assets.py`. Rebuild and inspect changes before committing. The README contains the corresponding contact and repository link targets.

## Generated images

The **Update Profile Assets** workflow (`.github/workflows/snake.yml`) runs daily at 00:17 UTC (05:47 IST), on pushes to `main`, on pull requests, and manually. It generates eight SVGs:

- Light and dark contribution snakes.
- Light and dark public GitHub statistics.
- Light and dark public repository language distributions.
- Light and dark isometric contribution calendars.

Statistics and language cards have animations disabled for readable static previews. The calendar comes directly from GitHub's contribution calendar, with one column per day and a logarithmic height scale to keep quiet days and busy days visible together. Dates, daily values, totals, and active-day counts are included in SVG titles and labels. This is a visualization of GitHub activity, rather than a score of engineering ability.

`scripts/build_calendar.py` only renders JSON. The workflow fetches the calendar separately with GitHub CLI, using the automatic `GITHUB_TOKEN`. No personal access token or external image hosting is required. To render locally, save this query's response to a JSON file:

```sh
gh api graphql -f query='query($login: String!) { user(login: $login) { login contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { contributionCount date weekday } } } } } }' -f login=Tejaa11 > /tmp/calendar.json
python3 scripts/build_calendar.py /tmp/calendar.json
python3 -m unittest discover -s tests -v
```

All eight generated images and static SVGs must pass validation before artifact upload. A failed generation blocks publishing and leaves the last successful images available. Pull requests generate review artifacts without publishing. Download `profile-assets` from a successful run to inspect them.

Only successful runs on `main` publish to the existing `output` branch. Publishing uses a normal Git push, stages the eight named image paths, and preserves branch history and unrelated files. Keep the `output` branch in place. Generation has read-only repository access and no persisted Git credentials; only publishing has `contents: write`. Direct actions are pinned to reviewed commits and the stats renderer to version 2.2.0. Update pins deliberately and inspect artifacts after upgrades.

To refresh, open **Actions → Update Profile Assets → Run workflow**, select `main`, and run it. Check both `generate` and `publish`. Generated image URLs include a `v` parameter to avoid stale GitHub image caches. Bump it in the README when adding images or changing their visual design, after confirming that the output files have been published. If publishing fails with HTTP 403, inspect repository/organization policies and branch rules before changing permissions. Do not assume a force-push or broader token is needed.

## Content and project evidence

VIGIL and LifeLens are team projects. The profile distinguishes Tejas's contribution from the overall project stack. Scan Notes and Field Notes are learning projects whose READMEs describe reproduction steps, limitations, and AI assistance. Keep these distinctions when updating copy. The LifeLens result and NEX-CELL role come from the existing profile; confirm any change with Tejas.

Pranati remains work in progress. Stockroom and Student Admin Dashboard stay in a collapsed progress section until public URLs and accurate descriptions are available. Do not publish private repository details or invent live/demo links. LinkedIn can block automated checks even when its URL works in a browser.
