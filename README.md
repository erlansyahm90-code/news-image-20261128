# Saturday 28 November 2026 — One Day of World News, One Picture

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/erlansyahm90-code/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/erlansyahm90-code/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the make.fun bounty **Sum up 28 November's world news in one image**:
https://make.fun/bounty/news-image-20261128

## The poster

A one-page news atlas for **Saturday 28 November 2026** — **40 stories in
6 sections**, every one of them verified from the global wires as having
happened or first been reported on that day. A red-ruled masthead spells
the date out in full, a globe band marks eight of the day's places beside
four "by the numbers" chips, and six full-width section bands hold the
stories in two columns:

- **WORLD** — Albania protests turn violent; blast beside an Afghan
  school kills 10; Myanmar strikes kill dozens; Houthi missiles at
  Riyadh intercepted; Iran vows to break the Hormuz blockade; two MSF
  staff killed in Gaza; M5.0 quake rattles Los Angeles; 14 dead on a
  migrant boat off the Canaries.
- **POLITICS** — Taiwan votes (KMT holds Taipei, DPP gains); Victoria's
  Labor landslide defeat; Spain votes tomorrow; Netanyahu offers
  Eisenkot first turn; Zelenskyy slams the "strange" Trump–Putin
  friendship; Falklands oil court rejects Argentina; US top court to
  rule on gun bans.
- **ECONOMY** — Black Friday online sales $13.1bn, a US record; global
  Black Friday online sales $82.7bn; in-store sales up 3.8%; Shopify
  $7.6bn; Thanksgiving storm power restored; Florida floods win
  disaster aid.
- **TECHNOLOGY** — OpenAI countersues Apple; AI race to clone GTA 6 for
  PC; US Air Force cloud hacked; UK benefits systems offline;
  Iran used Starlink in US attacks; Ukraine laser downs a jet drone;
  SAP confirms a cyber incident.
- **CULTURE** — Macy's 100th parade marches at last; WWE star Bronson
  Reed dies, 38; Queen Camilla on the joy of reading; Keanu Reeves
  visits Cheste; Turkey "destroyed" an opposition TV channel; Costa
  Rica bars UN rapporteur Albanese.
- **SPORT** — Man Utd 0–4 Brentford; Leeds 3–0 Coventry and Ipswich 2–2
  Villa; Rangers go top in Scotland; Real Madrid 1–2 Alaves; New
  Zealand beat England; Utah 12–0, a perfect season.

## How it is built

`build_image.py` (Pillow, DejaVu fonts) draws the 1024×1024 poster and
writes `entry.png`. `main.py` (stdlib only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so both grader runs
write byte-identical output. See `NOTES.md` for the full story list with
sources and verification dates.

## Run

```sh
python3 build_image.py        # renders entry.png (1024x1024, < 1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
