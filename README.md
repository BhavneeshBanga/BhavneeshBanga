<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./graph-still.svg">
  <img width="100%" alt="Bhavneesh Banga — My GitHub graph died. 123 live cells dwindle to zero in 193 generations." src="./graph.svg">
</picture>

I fed 52 weeks of GitHub activity into [Conway’s Game of Life](https://github.com/BhavneeshBanga/game-of-life-contribution-grid). Each of my **123 green days** started as a live cell. At generation **193**, the last two blinked out.

### Which Tuesday keeps the graph moving forever?

<img align="right" width="116" alt="The last seven weeks of the starting grid. A, B and C mark three empty Tuesdays in weeks 48, 49 and 50." src="./tuesdays.svg">

I tried turning **one** extra square green in the starting grid. Pick a Tuesday to see what happened.

<details>
<summary><kbd>A</kbd> &nbsp; Tuesday, week 48</summary>

**Frozen.** At generation 44, four cells settle into a 2 × 2 block. Each has exactly three neighbors, so the square stays put.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./week-48-still.svg">
  <img width="100%" alt="The board settles into a four-cell block." src="./week-48.svg">
</picture>

</details>

<details>
<summary><kbd>B</kbd> &nbsp; Tuesday, week 49</summary>

**Still moving.** At generation 42, five cells form a glider. Every four generations it moves one row down and one column left. The edges wrap, so it visits all 364 squares and returns to its exact starting pattern **1,456 generations** later.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./week-49-still.svg">
  <img width="100%" alt="A five-cell glider crosses the grid, wrapping around its edges." src="./week-49.svg">
</picture>

</details>

<details>
<summary><kbd>C</kbd> &nbsp; Tuesday, week 50</summary>

**Gone.** By generation 2, the extra square has left no trace. The board matches the original again, right down to the last two cells disappearing at generation 193.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./week-50-still.svg">
  <img width="100%" alt="The last two cells vanish at generation 193." src="./week-50.svg">
</picture>

</details>

[Python replay](./replay.py) &nbsp;·&nbsp; [Grid generator](https://github.com/BhavneeshBanga/game-of-life-contribution-grid/blob/7d9c8b7a17cb88e8951e043d944ddb55e712beee/life_grid.py)

## Hey, I’m Bhavneesh Banga.

I study computer science in Punjab, India (class of 2028). I’ve built two Python CLIs. Both answer to `bhav`.

- [**`bhav wake up`**](https://github.com/BhavneeshBanga/BhavAI-Terminal-Edition) starts **BhavAI**, a terminal coding agent that can read a repo, plan changes and edit files.
- [**`bhav init`**](https://github.com/BhavneeshBanga/Git_Github_clone_python) starts a repository in **bhavgit**, the little version of Git I wrote to understand what happens when I commit.

[**LocalDrop**](https://github.com/BhavneeshBanga/LocalDrop) lets you scan a QR code to share files over Wi-Fi. Somehow it escaped being called `bhav send`.

[LinkedIn](https://www.linkedin.com/in/bhavneeshbanga/) &nbsp;·&nbsp; [All projects](https://github.com/BhavneeshBanga?tab=repositories) &nbsp;·&nbsp; [Watch a black hole eat the graph](https://raw.githubusercontent.com/BhavneeshBanga/Black-Hole-Grid-Animation/main/dist/blackhole-grid-dark.svg)
