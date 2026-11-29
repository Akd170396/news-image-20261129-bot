# news-image-20261129-bot

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Akd170396/news-image-20261129-bot/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Akd170396/news-image-20261129-bot/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
(news-image-20261129, $100 prize pool).

## The entry

`entry.png` is a one-page newspaper front page — **THE WORLD TODAY** — summing up
Sunday 29 November 2026: 40 stories first reported that day, each with its source.

- **4 big stories, illustrated:** Myanmar's junta air strikes on a wedding venue
  and a school; Spain voting in a snap election that could end the Sanchez era;
  the blast beside an Afghan school that killed 10 students; the Israeli strike
  on an MSF clinic in Gaza that killed two of its staff.
- **A world map** with pins for 12 of the day's datelines, **12 stories in brief**
  and **24 one-liners**, from the magnitude-5 Los Angeles quake and Taiwan's
  local elections to the Libertadores final and the Qatar Grand Prix pole.
- **THE DAY IN UTC** strip and a **DATE CHECK** box listing older stories that
  were deliberately left out (the 27 Nov Kuwait drone attack, the 26 Nov Jazan
  refinery strike). Claims are tagged CLAIM — the Houthi airport claim is
  unconfirmed.
- Every story carries its source (BBC, Reuters, Al Jazeera, AP, ABC Australia,
  Indonesian media, …) — see `SOURCES.md` for the full list.

## How it works

The image is rendered locally by `render.py` (Pillow, DejaVu fonts; the map and
illustrations are simple geometric drawings, no photographs). `main.py` is
standard-library only: it copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, verifies the copy, and warns on stderr if the
picture is past the gate's limits, so the graded run is deterministic.

```sh
# re-render the image (needs Pillow)
python3 render.py

# run the entry program
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Links

- Bounty: https://make.fun/bounty/news-image-20261129
- make.fun: https://make.fun/?ref=s3svssng&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129

## License

MIT — see [LICENSE](LICENSE).
