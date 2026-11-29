# THE WORLD TODAY — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/aldi235/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/aldi235/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun competition
[`news-image-20261129`](https://make.fun/c/news-image-20261129)
— "Sum up 29 November's world news in one image" ($100).

## The image

`entry.png` is a 1024×1024 newspaper front page, **"THE WORLD TODAY —
Sunday, 29 November 2026"**, drawn with Python + Pillow by
`draw_news.py` (build-time only; the grader never runs it):

- **3 lead stories** — Spain votes in today's snap general election,
  with the People's Party ahead; Myanmar airstrikes kill ~60, including
  21 at a wedding in Moe Bye; the drone war at a record pace (Russia
  claims 1,246 Ukrainian drones downed overnight).
- **42 stories in total** across 7 regions — North America, Latin America,
  Europe, Middle East, Africa, Asia-Pacific, Tech/Science — each tagged
  with its source (Reuters, AP, NYT, MSF, UN, Guardian, …) and date.
- **A UTC timeline strip** of the day as it unfolded, a **schematic world
  map with 10 hotspots**, and a **markets panel** (Fri 27 Nov closes,
  reported Sat 28–Sun 29 Nov: S&P 500 7,297 +1.6%, Nasdaq 24,130 +2.3%,
  Brent $95.44, gold $3,650, silver $43.23 +7.9%, Bitcoin $59,255).

Every story happened or was first reported on Saturday 28 or Sunday
29 November 2026, except where a different date is tagged on the story
itself (the FCC's SpaceX authorisation, 25 Nov). The Trump–Xi–Putin
trilateral summit in Shenzhen was 19 November, so it is deliberately
**not** presented as 29 November news.

## The program

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), after validating
the PNG signature, 1024×1024 dimensions, the 1 MiB size cap, and the
closing IEND chunk, then verifies the copy is byte-identical.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Rebuild the image (optional — the PNG is already in the repo):

```sh
python3 draw_news.py
```

## License

MIT — see [LICENSE](LICENSE).
