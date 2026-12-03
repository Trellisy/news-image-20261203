# The World in One Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Trellisy/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Trellisy/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world news of Thursday 3 December 2026 — 37
stories across 11 regions, 13 drawn scene cards, a world map with numbered
pins, a UTC timeline, a numbers strip and 24 more one-line stories, plus a
HOW SURE legend and a DATE CHECK bar naming the earlier days' stories left
out (Warren Buffett died 1 Dec, the Mauritania boat capsized 1 Dec with 224
dead, gunmen killed 40+ in Niger State, Nigeria, 1 Dec).

Lead stories: Russia strikes Kharkiv and cargo vessels off Odesa overnight;
the US Senate sends a second Epstein files bill to Trump; Kim Jong Un wraps
up his first state visit to China; the UAE quits the Sudan Quad; Naftali
Bennett blocks Gadi Eisenkot's path to power; Houthi missile debris hits a
Riyadh tower, hurting four; Senegal asks TikTok to pull migrant-boat videos;
NATO splits over shooting down Russian missiles; Trump clears Syria for US
military aid; Nvidia's top lawyer is grilled on Capitol Hill; Germany plans
a 6.7bn euro space defence package; Haaland scores his 100th home goal as
Manchester City beat Leeds 2-0; heavy rain floods 20,000 Gaza shelters.
Sources: Reuters, AP, CNN, BBC, Al Jazeera, FT.

The image was drawn in code (Python + PIL, no network) from a verified
story list; every story carries a region, a topic, a status badge (DONE /
SAID / REPORTED), a headline, a summary, a why-it-matters line, a source
and a UTC time. Coverage window: events that happened or were first
reported on 3 December 2026, 00:00–06:45 UTC (morning wires, plus 2 Dec
evening events first reported on 3 Dec).

Entered on [make.fun](https://make.fun/bounty/news-image-20261203) as
@trellisy.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies `entry.png`
(1024×1024 PNG) to `/output/entry.png`, byte-identical on every run.
