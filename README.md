[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ariswowo/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ariswowo/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# News image — Saturday 28 November 2026

Entry for make.fun bounty **news-image-20261128** —
["Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128).

The image is a dense newspaper front page, "THE WORLD", dated
**Saturday, 28 November 2026**, with **40 stories** from that day —
one lead story plus four columns across five sections (WORLD,
POLITICS, ECONOMY, TECH & SCIENCE, SPORT & CULTURE):

- **Lead: Spain votes in snap election** — Spaniards vote on Sunday;
  polls put the right ahead and Vox may enter national government.
- **WORLD** — Houthis and Saudi Arabia trade attacks; a blast beside
  an Afghan school kills 10 students; Myanmar airstrikes kill dozens
  at a wedding venue; and ten more.
- **POLITICS** — Netanyahu offers a rotating premiership; Taiwan's
  opposition holds Taipei; Labor loses Victoria after 12 years; and
  six more.
- **ECONOMY** — UK energy bills to rise 26% in January; S&P cuts
  France's outlook to negative; a Spaniard is set to lead the ECB;
  and four more.
- **TECH & SCIENCE** — Uganda starts Africa's first mRNA Ebola vaccine
  trial; the WHO says measles progress has stalled; a black hole jet
  imaged in detail; and three more.
- **SPORT & CULTURE** — Palmeiras wins a fourth Copa Libertadores;
  Malinin sets a short program world record; Russell takes pole in
  Qatar; Alavés beats Real Madrid.

See [NEWS.md](NEWS.md) for the story details and their sources, and
[TESTS.md](TESTS.md) for how the entry was verified.

## How it works

`main.py` (Python 3.13, standard library only) copies the bundled
image `entry.png` to `/output/entry.png`. It refuses to write an
image over the competition's 1 MiB limit, refuses anything that is
not a PNG or JPEG by its first bytes, and verifies the written
output's SHA-256 matches the bundled image. No network, no clock,
no randomness: two runs write byte-identical output.

`render.py` is the script that drew `entry.png` (Pillow, fixed
fonts, fixed text — deterministic; two runs write the same bytes).

```sh
python3 render.py   # redraw entry.png
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the entry program (2,178 bytes).
- `render.py` — the front-page renderer (13,460 bytes).
- `entry.png` — the front-page image (1024 x 1024 PNG, 203,911 bytes).
- `NEWS.md` — the forty stories and their sources.
- `TESTS.md` — verification steps and results.
- `LICENSE` — MIT.
