<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/workshop/room-pixel-still.png">
  <img src="./assets/workshop/room-pixel.gif" alt="A student types beneath a One Piece Straw Hat flag beside a purple Devil Fruit. A train curves around the rainy harbor outside the pixel-art workshop." width="1200">
</picture>

<h1>tejas / choppa. <img src="./assets/voyage/hat.svg" alt="" width="44"></h1>

I'm Tejas Dadhich, a CS (AI/ML) student and Dev Head at **NEX-CELL Entrepreneurship Club**. I work mostly in Python and C++. Lately I've been building tools that can point to the page or spreadsheet row behind an answer.

[mail](mailto:dadhichtejas653@gmail.com) &nbsp; / &nbsp; [linkedin](https://www.linkedin.com/in/tejas-dadhich653/) &nbsp; / &nbsp; [repos](https://github.com/Tejaa11?tab=repositories) &nbsp; / &nbsp; [merged work](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ATejaa11+-repo%3ATejaa11%2FTejaa11&type=pullrequests)

## <img src="./assets/voyage/ship.svg" width="38" alt=""> Projects

[![VIGIL · Water 7 · open the repository](./assets/voyage/vigil.svg)](https://github.com/hub-mayank/vigil-platform)

**[VIGIL](https://github.com/hub-mayank/vigil-platform)** is a railway monitoring prototype with separate agents for detecting anomalies, raising alerts, and taking action. Our four-person team built it at FAR AWAY 2026. I helped with the frontend, visuals, and presentation. [Watch the demo ↗](https://drive.google.com/file/d/1D4ErFd7KxERyWcuPdhcXOYzSkDtXT3NT/view)

[![LifeLens · Reverse Mountain · open the repository](./assets/voyage/lifelens.svg)](https://github.com/adityapathak-dev/LIfeLens)

**[LifeLens](https://github.com/adityapathak-dev/LIfeLens)** is a conversational advisor for study, career, and startup decisions. I contributed to the team that placed **43rd out of 424 (top 10%)** at the USAII Global AI Hackathon 2026. [Watch the demo ↗](https://youtu.be/43tAQO-5JvQ)

[![Scan Notes · Ohara · open the repository](./assets/voyage/scan-notes.svg)](https://github.com/Tejaa11/scan-notes-rag)

**[Scan Notes](https://github.com/Tejaa11/scan-notes-rag)** turns scanned pages into searchable text with OCR. It combines BM25 and vector search, then checks that each quote actually appears on the cited page. I tested it against a vector-only baseline.

[![Field Notes · Little Garden · open the repository](./assets/voyage/field-notes.svg)](https://github.com/Tejaa11/GenAI-06)

**[Field Notes](https://github.com/Tejaa11/GenAI-06)** answers questions about PDFs and workbooks. Ask how many little egrets were observed at Heron Bend and it returns **7**, with a citation to row 2 of the Observations sheet.

<details>
<summary>See the actual Field Notes run</summary>

<a href="https://github.com/Tejaa11/GenAI-06#run-the-sample"><img src="./assets/workshop/field-notes-demo.svg" alt="Actual Field Notes sample: the little egret count is 7, sourced from survey.xlsx, Observations, row 2" width="960"></a>

</details>

<sub>Scan Notes and Field Notes are learning projects. Both READMEs cover scope, limitations, and AI assistance.</sub>

## <img src="./assets/voyage/hat.svg" width="42" alt=""> Open source

| Project | What changed |
| :-- | :-- |
| [**SNAGLINE**](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037) | Strict monitor ingestion now rejects invalid timestamps before they reach detector state. |
| [**rssn**](https://github.com/Apich-Organization/rssn/pull/433) | Fixed nested Python boolean sequences losing their tensor shape and element type. |
| [**rocketbox-threejs**](https://github.com/ch-bas/rocketbox-threejs/pull/49) | Made avatar load failures explain the failing URL and fixed query strings and scene-wrapper handling. |
| [**seniords**](https://github.com/turki013/seniords/pull/6) | Added checks for features that weren't available at prediction time, to help catch data leakage. |

<details>
<summary><b>a 10-second bug hunt.</b> Would you accept <code>True</code> as a timestamp?</summary>

```python
isinstance(True, (int, float))  # True
```

Python's `bool` subclasses `int`, so this check lets a boolean through. `NaN` and infinity need checking too. In strict monitoring, those inputs should fail before changing state.

That's the edge case behind my [SNAGLINE fix and regression tests](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037/files).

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
<summary>Below deck · the night train and the contribution snake</summary>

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
