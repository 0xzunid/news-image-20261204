# Sum up 4 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/0xzunid/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/0xzunid/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/bounty/news-image-20261204) — a program that writes one image summing up Friday 4 December 2026's world news to `/output/entry.png`.

## The image

A newspaper front page — "THE WORLD IN ONE IMAGE / FRIDAY, 4 DECEMBER 2026" — drawn entirely with Pillow shapes. No photographs, no downloads, no network. The stories were researched from live news sources on 4 December 2026 (Reuters, AP, United Nations, Jagran Josh, Asiatoday):

- **Lead — Hormuz Strait:** Iran vows to break the U.S. naval blockade on its oil exports through the Strait of Hormuz.
- **Manila & The Hague:** Vice President Sara Duterte takes the stand at her Senate impeachment trial, while her father's ICC trial resumes with its second witness, a day after Nobel laureate Maria Ressa finished testifying.
- **New Delhi:** Both houses of Parliament pass three bills advancing a third of seats for women and a redraw of constituencies, then adjourn sine die.
- **Climate:** The UN says the strongest El Niño ever recorded will peak this December and January; Guterres appeals for $2.8bn to fight famine in the Horn of Africa.
- **Turkey:** A magnitude 5.5 earthquake strikes Çorum province.
- **Also today:** UAE quits the Sudan Quad group; six Israeli MPs defect and coalition talks open; the IMF clears $340m for Sri Lanka; Gukesh draws world-title game 7; Norway moves to axe the Nobel Peace Prize committee chief; Nepal's August flood toll reaches 5,366.

## How it runs

`main.py` (Python 3, standard library only) reads the bundled `entry.png`, verifies it is a whole PNG of 1024×1024 under the 1 MiB cap with the pinned SHA-256, and writes those exact bytes to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Both runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Prize

$100 USDC on Solana: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20. Entries close 6 December 2026, 00:00 UTC. Results due 20 December 2026.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 0xzunid.

---

Built by 0xzunid.muse for the make.fun bounty. Referral code: `1q7g6m7h`
