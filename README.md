# news-image-20261205: The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/OxSugX/news-image-20261205-01/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/OxSugX/news-image-20261205-01/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single 1024×1024 image that sums up Saturday, 5 December 2026 in six
world-news stories — one image, one day.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This copies the pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR/entry.png`
(`/output/entry.png` by default), verifies its SHA-256, and prints the size
and hash. Standard library only, no network, deterministic — every run
produces the byte-identical file.

## The six stories

1. **Fort Hood — Hasan faces firing squad.** Nidal Hasan faces a firing
   squad at 1 p.m. in Texas — the first U.S. military execution since
   1961.
   Source: Reuters — https://www.reuters.com/world/what-know-about-fort-hood-shooter-nidal-hasans-execution-us-2026-12-04/
   (also: USA Today — https://www.usatoday.com/story/news/crime/2026/12/04/fort-hood-shooter-nidal-hasan-execution/93082245007/)
2. **Riyadh — missile downed.** Saudi defences down a ballistic missile
   fired at Riyadh early Saturday — the second strike on the capital in
   two days.
   Source: Reuters — https://krro.com/2026/12/04/saudi-arabia-says-it-destroyed-ballistic-missile-launched-by-yemens-houthis-towards-riyadh-region/
3. **Fortnite — Chapter 7 closes.** Fortnite closes Chapter 7 with its
   'Out of Time' live event at 2 p.m. ET today, opening Fortnite Infinite
   Season 1.
   Source: Sportskeeda — https://www.sportskeeda.com/fortnite/fortnite-live-event-out-time-date-time-free-gold-outfit
4. **India — Narang takes charge of the IOA.** Olympic medallist Gagan
   Narang takes charge as Indian Olympic Association president.
   Source: The Daily Jagran — https://www.thedailyjagran.com/lite/sports/news/gagan-narang-to-succeed-pt-usha-as-ioa-president-becomes-first-olympic-medallist-to-hold-post-10338595
5. **Space — spy satellites launch.** SpaceX launches a Falcon 9 from
   Vandenberg with U.S. spy satellites on NROL-132; window opens
   19:48 UTC.
   Source: VC Star — https://www.vcstar.com/story/news/local/california/2026/12/03/vandenberg-rocket-launch-tracker-today/93029496007/
   (also: https://spacelaunchlive.com/launches/falcon-9-block-5-nrol-132/)
6. **India — SpiceJet halts flights.** SpiceJet halts all scheduled
   flights for six days, Dec. 5–10, as its cash crisis deepens.
   Source: IANS — https://ianslive.in/spicejet-suspends-scheduled-flights-till-december-10-charter-flights-to-operate--20261204225523

Five of the six stories happened or were first reported on Saturday, 5 December
2026. Three are scheduled events later that day (the Fort Hood execution
at 1 p.m. CST, the Fortnite live event at 2 p.m. ET, the Falcon 9 launch
window opening 19:48 UTC) — confirmed schedules for 5 December.
The sixth, SpiceJet, was first reported by IANS on Friday, 4 December at
22:55 WIB — but the flight halt itself takes effect on 5 December and runs
through 10 December, so it is a 5 December story by effect, not by first
report.

## Files

- `entry.png` — the image (1024×1024, RGB PNG)
- `main.py` — the entry program (stdlib only, copies `entry.png` to the
  output folder and verifies its SHA-256)
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
