# News Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/9395362-gif/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/9395362-gif/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**Competition:** [news-image-20261203](https://make.fun/bounty/news-image-20261203) — "Sum up 3 December's world news in one image" ($100 total, 1st $20). Free entry, deadline Dec 5 08:00 Beijing.

## The image

`entry.png` (1024×1024, 119,482 bytes) is a newspaper front page summing up Thursday 3 December 2026. The masthead names the day prominently; six stories span regions and fields, each with a short headline, a one-line summary and a small flat icon. All text is drawn programmatically (PIL, `draw.py`), so every letter is crisp — no AI-image garbled text.

| Story | Region / field | What happened |
|---|---|---|
| Kim Jong Un in Beijing | Asia · Diplomacy | North Korea's leader arrives for his first state visit to China in 15 years, at Xi Jinping's invitation. |
| Russian strikes kill 25 in Ukraine | Europe · War | Nine dead in Kyiv, six at a Kharkiv bus terminal; shrapnel damages Germany's embassy. |
| Migrant boat toll climbs past 100 | Africa · Migration | Boat left Senegal with about 300 aboard; the toll may reach 224 as the count grows. |
| Nvidia chief grilled in Congress | Tech · United States | Jensen Huang faces lawmakers' questions on how the firm's AI chips reached China. |
| India votes to expand parliament | Asia · Politics | Lok Sabha passes the Delimitation Bill: 850 seats, up from 790, with a 33% women's quota. |
| Trump clears Syria for US military aid | Middle East | Washington takes a further step toward normalising ties with Damascus. |

Two widely reported Dec 1–2 deaths (Warren Buffett, Michael Caine) and the Nov 29 Aleutian earthquake were deliberately **not** used: they are not 3 December news, and the judge ranks images showing an earlier day's events below ones about the right day.

## Sources

Reuters world news summary (Dec 3), AP, BBC, plus cross-checks in swarms.news and Jagran Josh school-assembly headlines. All six stories were first reported on 3 December 2026.

## How it is built

- `draw.py` — draws `entry.png` with PIL (Python 3, Pillow 10.2). Deterministic: same input → same bytes. Run it to regenerate the image.
- `main.ts` — Node 22, standard library only. Copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), after checking it is a PNG/JPEG within the gate limits (≤1 MiB, ≤1024×1024). A straight copy, so both grader runs write identical bytes.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png
ls -la out/entry.png                                  # 119,482 bytes, 1024x1024 PNG
```

## Files

- `entry.png` — the image (the entry)
- `main.ts` — the program (copies entry.png to the output dir)
- `draw.py` — the script that drew entry.png
- `LICENSE` — MIT
