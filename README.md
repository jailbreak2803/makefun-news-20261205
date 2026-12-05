# makefun-news-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jailbreak2803/makefun-news-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jailbreak2803/makefun-news-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page that sums up the world news of Saturday 5 December 2026 in a single image: six stories — the Sarov nuclear-centre blast, a US F-16 down near Hormuz, Papua's riot toll, bitcoin's two-year low, the browsers' encryption switch, and the Vatican abuse report — each captioned with its sources printed on the picture. The program itself simply delivers that picture as `entry.png`.

## The six stories (sources as printed on the picture)

1. **Blast at nuclear centre kills 5** — A powder charge blows up at the Sarov weapons research site in Russia; officials say there is no radiation risk. *WSJ · CNN*
2. **F-16 down near Hormuz** — A US jet crashes near the Strait of Hormuz; a drone boat rescues the pilot. *Reuters · WSJ*
3. **Papua riots: 62 dead** — Indonesian police raise the toll: 69 injured, over 11,000 evacuated. *NHK · Al Jazeera*
4. **Bitcoin sinks to 2-year low** — Crypto tumbles 14% as an AI encryption alert rattles markets. *Reuters · Manila Times*
5. **Browsers ditch P-256 crypto** — Google and Mozilla drop the standard after an NSA AI warning. *Reuters · Google*
6. **Vatican abuse report bites** — A Vatican panel faults the Church over clergy-abuse survivors. *Reuters · Manila Times*

Every headline was cross-checked against at least two independent outlets before it went on the page, and the event dates were checked, not just the publication dates. The layout uses large, high-contrast type so the headlines and source lines stay readable when the 1024×1024 picture is scaled down to a 300×300 thumbnail; this was verified on a downscaled copy before submission (three layout rounds were needed to stop summary text colliding with the source lines).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=s30vf28a&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
