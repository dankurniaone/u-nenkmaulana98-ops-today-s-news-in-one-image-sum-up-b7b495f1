# The World in One Day — Sunday 6 December 2026

A single newspaper front page summing up the world news of Sunday 6 December 2026: 48 dated stories across 10 regions, each with a verification status tag, a big-number strip, a UTC timeline, three real file photos, and a written date check. Built for the make.fun bounty below.

[Bounty page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dankurniaone/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dankurniaone/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

## How it works

`render.py` draws the page with Pillow at build time and writes `assets/entry.png` (1024x1024, under 1 MiB). `main.py` copies that image to the output path, so the graded run needs no network.

```sh
python3 render.py
python3 main.py /output/entry.png
```

Every story happened or was first reported on 6 December 2026, dated by first report in any time zone. Photos are real freely-licensed file photos (Wikimedia Commons / US Air Force), credited in their captions.
