<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/harbor-still.png?v=1">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/harbor.gif?v=1" alt="A student types beneath a One Piece Straw Hat flag beside a purple Devil Fruit. A train curves around the harbor outside the pixel-art workshop." width="1200">
</picture>

<h1>Tejas Dadhich <samp>/ choppa</samp> <img src="./assets/voyage/hat.svg" alt="" width="44"></h1>

CS (AI/ML) student. I build tools that show where an answer came from, down to the page or row.<br>
Dev Head at **NEX-CELL Entrepreneurship Club** · Python / C++

[Email](mailto:dadhichtejas653@gmail.com) &nbsp; / &nbsp; [LinkedIn](https://www.linkedin.com/in/tejas-dadhich653/) &nbsp; / &nbsp; [Repos](https://github.com/Tejaa11?tab=repositories) &nbsp; / &nbsp; [Merged PRs](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ATejaa11+-repo%3ATejaa11%2FTejaa11&type=pullrequests)

<picture>
  <source media="(max-width: 600px)" srcset="./assets/voyage/bug-hunt-mobile.svg">
  <img src="./assets/voyage/bug-hunt.svg" alt="Wanted, SNAGLINE PR 1037. Can True sneak past this timestamp check? isinstance(True, (int, float))" width="960">
</picture>

<details>
<summary>Reveal the answer and my merged fix in SNAGLINE</summary>

**Yes.** Python treats `bool` as a subclass of `int`, so `isinstance(True, (int, float))` returns `True`. That lets a boolean pass as a timestamp. My fix rejects invalid timestamps before they reach the detector, including `NaN` and infinity.

[See the patch and regression tests ↗](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037/files)

</details>

## <img src="./assets/voyage/ship.svg" width="38" alt=""> Projects

[![VIGIL · Water 7 · open the repository](./assets/voyage/vigil.svg)](https://github.com/hub-mayank/vigil-platform)

**[VIGIL](https://github.com/hub-mayank/vigil-platform)** is a prototype that flags anomalies in railway sensor data. I helped our four-person team with the frontend, visuals, and presentation at FAR AWAY 2026. [Watch the demo ↗](https://drive.google.com/file/d/1D4ErFd7KxERyWcuPdhcXOYzSkDtXT3NT/view)

[![LifeLens · Reverse Mountain · open the repository](./assets/voyage/lifelens.svg)](https://github.com/adityapathak-dev/LIfeLens)

**[LifeLens](https://github.com/adityapathak-dev/LIfeLens)** helps people explore study, career, and startup decisions. Our team placed **43rd out of 424 (top 10%)** at the USAII Global AI Hackathon 2026. [Watch the demo ↗](https://youtu.be/43tAQO-5JvQ)

[![Scan Notes · Ohara · open the repository](./assets/voyage/scan-notes.svg)](https://github.com/Tejaa11/scan-notes-rag)

**[Scan Notes](https://github.com/Tejaa11/scan-notes-rag)** combines OCR, BM25 and vector search to find quotes in scans. It checks each quote against the cited page. I tested it against a vector-only baseline.

[![Field Notes · Little Garden · open the repository](./assets/voyage/field-notes.svg)](https://github.com/Tejaa11/GenAI-06)

**[Field Notes](https://github.com/Tejaa11/GenAI-06)** answers questions about PDFs and workbooks. Ask how many little egrets were observed at Heron Bend and it returns **7**, with a citation to row 2 of the Observations sheet.

<details>
<summary>See the actual Field Notes run</summary>

<a href="https://github.com/Tejaa11/GenAI-06#run-the-sample"><img src="./assets/workshop/field-notes-demo.svg" alt="Actual Field Notes sample: the little egret count is 7, sourced from survey.xlsx, Observations, row 2" width="960"></a>

</details>

<sub>Scan Notes and Field Notes are learning projects. Both READMEs cover scope, limitations, and AI assistance.</sub>

## <img src="./assets/voyage/hat.svg" width="42" alt=""> Open source

[![Grand Line Gazette with recent upstream merges and recent pushes to public projects](https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/gazette.svg?v=1)](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3ATejaa11+-user%3ATejaa11+sort%3Aupdated-desc&type=pullrequests)

[Browse merged PRs ↗](https://github.com/search?q=is%3Apr+is%3Amerged+is%3Apublic+author%3ATejaa11+-user%3ATejaa11+sort%3Aupdated-desc&type=pullrequests) &nbsp; / &nbsp; [Recently updated repos ↗](https://github.com/Tejaa11?tab=repositories&sort=updated)

<details>
<summary>Four patches I’d show in a code review</summary>

| Project | What changed |
| :-- | :-- |
| [**SNAGLINE**](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037) | Strict monitor ingestion now rejects invalid timestamps before they reach detector state. |
| [**rssn**](https://github.com/Apich-Organization/rssn/pull/433) | Fixed nested Python boolean sequences losing their tensor shape and element type. |
| [**rocketbox-threejs**](https://github.com/ch-bas/rocketbox-threejs/pull/49) | Made avatar load failures explain the failing URL and fixed query strings and scene-wrapper handling. |
| [**seniords**](https://github.com/turki013/seniords/pull/6) | Added checks for features that weren't available at prediction time, to help catch data leakage. |

</details>

## <img src="./assets/voyage/fruit.svg" width="34" alt=""> In the workshop

**Pranati**, with team Navadhara — exploring leaf photos as a signal for hyperlocal air-quality estimates. Vision analysis, geospatial interpolation, and a lot still to figure out.

Also working through [DSA in C++](https://github.com/Tejaa11/DSA). Stockroom and Student Admin Dashboard are in progress.

<p>
  <img src="./assets/icons/python.svg" alt="Python" width="32" height="32"> &nbsp;
  <img src="./assets/icons/cplusplus.svg" alt="C++" width="32" height="32"> &nbsp;
  <img src="./assets/icons/typescript.svg" alt="TypeScript" width="32" height="32"> &nbsp;
  <img src="./assets/icons/react.svg" alt="React" width="32" height="32"> &nbsp;
  <img src="./assets/icons/fastapi.svg" alt="FastAPI" width="32" height="32"> &nbsp;
  <img src="./assets/icons/sqlite.svg" alt="SQLite" width="32" height="32"> &nbsp;
  <img src="./assets/icons/git.svg" alt="Git" width="32" height="32">
</p>

## <img src="./assets/voyage/ship.svg" width="38" alt=""> GitHub activity

Each tile is a day on the Grand Line. Gold marks days with 10 or more contributions.

<img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/grand-line.svg?v=1" alt="Daily GitHub contributions over the past year, from deep blue for zero to gold for ten or more. A ship sails between two islands above the calendar." width="960">

<p align="center">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/crew-log.svg?v=1" alt="Public GitHub stats including stars, commits, pull requests, issues and repositories contributed to" width="405">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/languages.svg?v=1" alt="Top languages by share of code in public repositories" width="405">
</p>

<sub>Updated daily. Commit and repository counts cover the past year. Language percentages reflect code volume in public repositories.</sub>

<details>
<summary>Below deck · workshop scenes, night train and contribution snake</summary>

The workshop follows India time. Visit it in [daylight](https://raw.githubusercontent.com/Tejaa11/Tejaa11/main/assets/workshop/room-day.gif), at [sunset](https://raw.githubusercontent.com/Tejaa11/Tejaa11/main/assets/workshop/room-sunset.gif), or on a [rainy night](https://raw.githubusercontent.com/Tejaa11/Tejaa11/main/assets/workshop/room-pixel.gif).

Every building is a week. Every lit window is a day I contributed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/night-train-dark.svg?v=4">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/night-train-light.svg?v=4" alt="A city made from Tejas's GitHub activity: weekly buildings, daily windows, and an animated train" width="960">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-contribution-grid-snake-dark.svg?v=2">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-contribution-grid-snake.svg?v=2" alt="Animated contribution snake" width="960">
</picture>

</details>

---

Got a weird bug, an AI idea, or a hackathon team? [Say hi.](mailto:dadhichtejas653@gmail.com)
