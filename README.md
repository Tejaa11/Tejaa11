<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/workshop/room-pixel-still.png">
  <img src="./assets/workshop/room-pixel.gif" alt="A student types beneath a One Piece Straw Hat flag beside a purple Devil Fruit. A train curves around the rainy harbor outside the pixel-art workshop." width="1200">
</picture>

<h1>tejas / choppa.</h1>

<samp>CS (AI/ML) student. Open-source side quests. Occasionally a hackathon.</samp>

I'm Tejas Dadhich, Dev Head at **NEX-CELL Entrepreneurship Club**. Lately I've been working on Python and C++, experimenting with local AI, and fixing the small things that break other people's code.

[mail](mailto:dadhichtejas653@gmail.com) &nbsp; / &nbsp; [linkedin](https://www.linkedin.com/in/tejas-dadhich653/) &nbsp; / &nbsp; [repos](https://github.com/Tejaa11?tab=repositories) &nbsp; / &nbsp; [merged work](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ATejaa11+-repo%3ATejaa11%2FTejaa11&type=pullrequests)

### patches that made it upstream

A few small contributions you can actually read through.

| Project | What changed |
| :-- | :-- |
| [**SNAGLINE**](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037) | Strict monitor ingestion now rejects invalid timestamps before they reach detector state. |
| [**rssn**](https://github.com/Apich-Organization/rssn/pull/433) | Fixed nested Python boolean sequences losing their tensor shape and element type. |
| [**rocketbox-threejs**](https://github.com/ch-bas/rocketbox-threejs/pull/49) | Made avatar load failures explain the failing URL; fixed query strings and scene-wrapper handling. |
| [**seniords**](https://github.com/turki013/seniords/pull/6) | Added checks for features that weren't available at prediction time, to help catch data leakage. |

<details>
<summary><b>a 10-second bug hunt.</b> Would you accept <code>True</code> as a timestamp?</summary>

```python
isinstance(True, (int, float))  # True
```

Python's `bool` subclasses `int`, so this check lets a boolean through. `NaN` and infinity need checking too. In strict monitoring, those inputs should fail before changing state.

That's the edge case behind my [SNAGLINE fix and regression tests](https://github.com/Under-Research-Labs/SNAGLINE/pull/1037/files).

</details>

### things from the workbench

**[VIGIL](https://github.com/hub-mayank/vigil-platform)** — Railway anomaly-monitoring prototype with monitoring, alerting, and action agents. A four-person build at FAR AWAY 2026; I contributed presentation, visuals, and frontend support. [Watch the demo ↗](https://drive.google.com/file/d/1D4ErFd7KxERyWcuPdhcXOYzSkDtXT3NT/view)

**[LifeLens](https://github.com/adityapathak-dev/LIfeLens)** — A conversational advisor for exploring study, career, and startup decisions. Team contributor; **43/424, top 10% finalist** at the USAII Global AI Hackathon 2026. [Watch the demo ↗](https://youtu.be/43tAQO-5JvQ)

**[Scan Notes](https://github.com/Tejaa11/scan-notes-rag)** — Scanned pages → OCR → hybrid retrieval → page-cited quotes. A small experiment comparing BM25 + vector retrieval with a baseline.

**[Field Notes](https://github.com/Tejaa11/GenAI-06)** — Ask a PDF or workbook a question and see which page or row supports the answer. Here's a real run on the sample workbook:

<a href="https://github.com/Tejaa11/GenAI-06#run-the-sample"><img src="./assets/workshop/field-notes-demo.svg" alt="Actual Field Notes sample: the little egret count is 7, sourced from survey.xlsx, Observations, row 2" width="960"></a>

<sub>VIGIL and LifeLens are team projects. Scan Notes and Field Notes are learning projects; their READMEs include scope, limitations, and AI-assistance notes.</sub>

### still on the desk

**Pranati**, with team Navadhara — exploring leaf photos as a signal for hyperlocal air-quality estimates. Vision analysis, geospatial interpolation, and a lot still to figure out.

Also working through [DSA in C++](https://github.com/Tejaa11/DSA). Stockroom and Student Admin Dashboard are in progress; public details will follow when they're ready.

<p>
  <img src="./assets/icons/python.svg" alt="Python" width="32" height="32"> &nbsp;
  <img src="./assets/icons/cplusplus.svg" alt="C++" width="32" height="32"> &nbsp;
  <img src="./assets/icons/typescript.svg" alt="TypeScript" width="32" height="32"> &nbsp;
  <img src="./assets/icons/react.svg" alt="React" width="32" height="32"> &nbsp;
  <img src="./assets/icons/fastapi.svg" alt="FastAPI" width="32" height="32"> &nbsp;
  <img src="./assets/icons/sqlite.svg" alt="SQLite" width="32" height="32"> &nbsp;
  <img src="./assets/icons/git.svg" alt="Git" width="32" height="32">
</p>

### the night train

Every building is a week. Every lit window is a day I contributed. The train just keeps going.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/night-train-dark.svg?v=4">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/night-train-light.svg?v=4" alt="A city made from Tejas's GitHub activity: weekly buildings, daily windows, and an animated train" width="960">
</picture>

<details>
<summary>the numbers, if you're curious</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-stats.svg?v=2">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-stats-light.svg?v=2" alt="Public GitHub statistics" width="440">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/top-languages-dark.svg?v=2">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/top-languages-light.svg?v=2" alt="Language distribution in public repositories" width="360">
</picture>

Repository language distribution describes code volume, rather than proficiency. Images refresh daily.

</details>

<details>
<summary>and the snake has to eat too.</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-contribution-grid-snake-dark.svg?v=2">
  <img src="https://raw.githubusercontent.com/Tejaa11/Tejaa11/output/github-contribution-grid-snake.svg?v=2" alt="Animated contribution snake" width="960">
</picture>

</details>

---

<samp>Got a weird bug, an AI idea, or a hackathon team? [Say hi.](mailto:dadhichtejas653@gmail.com)</samp>
