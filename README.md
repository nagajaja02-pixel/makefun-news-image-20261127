# THE WORLD IN ONE DAY — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/nagajaja02-pixel/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/nagajaja02-pixel/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty **news-image-20261127**: "Sum up 27 November's
world news in one image" — https://make.fun/bounty/news-image-20261127.
Adapted from the previous day's V7 entry (news-image-20261119, rank
196/18,695), redrawn for 27 November 2026.

## The image

A 1024×1024 premium newspaper front page (navy / ivory / gold / red) with
**28 verified stories** from Friday 27 November 2026:

- **Hero:** drones kill two Italian technicians at a Kuwait air-defence site;
  Italy and Kuwait blame Iran, Tehran denies it (Reuters · AP).
- **Panels:** Thanksgiving storm leaves 900,000 without power on the US East
  Coast (AP · BBC); AI stocks rebound as Nasdaq jumps 2% (Reuters ·
  Bloomberg).
- **Features:** Zelensky: Putin "can't be a friend" (BBC); EU summit ends with
  no budget deal (Reuters); Myanmar refuses to carry out ICJ orders (AP);
  Ukraine downs a Russian drone with a laser (AP); Russian drones cut power
  in six Ukrainian regions (Reuters); Canada upholds its religious-symbols
  ban (BBC); NZ coalition falls one seat short (BBC); Ebola passes 12,000
  cases in Congo (AP); Israeli strikes kill 8 in Gaza (AP); blast injures 7
  at a Bangkok oil plant (AP).
- **Digest:** 15 more stories (Tokyo inflation, China chip surge, US trade
  deficit, Trump on GDP, ECB, Kim Jong Un, Spain debate, Taiwan vote, Kenya
  cult verdict, Mexico DEA protest, Norse Atlantic, SAP, Air Force cloud
  breach, Antarctic sea ice, Venezuela/Iraq and OPEC).
- **Map:** the 8 biggest stories placed on a stylised world map.

Every story happened, or was first reported, on 27 November 2026. Disputed
claims are attributed, not stated as fact. A DATE CHECK line in the footer
lists the neighbouring days' news that was deliberately left out.

## How it is built

`draw.py` (Python 3, Pillow, no network) draws the whole front page in code
and writes `entry.png`. `main.ts` (Node 22, standard library only) copies
`entry.png` to the grader's output directory, byte for byte.

```sh
python3 draw.py        # renders entry.png (1024x1024, <=1 MiB)
node main.ts           # copies entry.png to /output/entry.png
```

Two consecutive runs of `draw.py` produce byte-identical output
(deterministic: fixed random seeds, no timestamps, no network).

## License

MIT. See LICENSE.
