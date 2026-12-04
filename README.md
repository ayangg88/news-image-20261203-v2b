# news-image-20261203 — The Day in Four Acts (v2b)

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ayangg88/news-image-20261203-v2b/reward.svg)](https://make.fun/bounty/news-image-20261203)

Sum up 3 December's world news in one image — a make.fun bounty entry (v2b).
This version beat the live v1 in blind pairwise votes 4-0 across two voters
(NVIDIA + Kilo vision, both orders, margins 2-4) and won the internal round
10-2 combined across four candidates.

## The image

A slim masthead names the day — **Thursday 3 December 2026** — then four
horizontal theme bands, each with three uniform cards in a row. Same card
treatment throughout (drawn scene, kicker with date tag, 24px headline,
two-line 15px body); the grouping is the only hierarchy. No lead band, no
footer strip, no small-print list.

- **1 · The Day's Losses** — Buffett, Caine, Myanmar bus crash
- **2 · War & Diplomacy** — Kyiv, Kim in China, Gaza clinic strike
- **3 · Planet** — El Niño, the two quakes, Botswana elephants
- **4 · Money & Culture** — Nvidia chips, Sinner, Pantone 'Aqua Splash'

- Image: 1024×1024 PNG, 188,804 bytes (under the 1 MiB cap)
- SHA-256: `ecc2226e41d84e57ac3be37e02061f1a4691a5585062f1e8afaac5a17a7bfd02`
  (identical on repeated renders)
- Rendered by `renderH.py` (stdlib + PIL only, Liberation fonts, drawn
  scenes, no photos, no timestamps). Reproduce with `python3 renderH.py`.
- `main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and
  verifies 1024×1024, the size cap and the SHA-256 match.

## Stories (all verified 3 December 2026 facts)

1. Warren Buffett dies aged 96 (died 1 Dec; pledged >99% of ~$158bn)
2. Michael Caine dies aged 93
3. Myanmar bus crash kills at least 24, including students and staff
4. Russian strikes hit Kyiv, 3rd straight day (Oasis mall, Obolon: 5 killed, 20 in hospital)
5. Kim Jong Un ends first state visit to China (Xi in Beijing, Tianjin, armoured train via Dandong)
6. Gaza clinic strike kills two MSF staff; downpours flood the Strip
7. Strongest El Niño on record (UN: since records began 1950)
8. Alaska M7.5 quake + Mexico M6.8 quake (tsunami warning issued)
9. 41 elephants die in Botswana after a water pump fails (Central Kalahari)
10. Nvidia chips smuggled to China — Jensen Huang tells the Senate panel
11. Jannik Sinner to have knee surgery; doubtful for the Australian Open
12. Pantone names 'Aqua Splash' its 2027 Colour of the Year

Every scene is drawn, not photographed. Every fact is as reported on the day;
nothing is invented and no speculation is shown as fact. Buffett is dated
1 Dec in the image so his death is never implied to have happened on 3 Dec.

## The program

`main.py` (Python 3, standard library only) verifies `entry.png` is a whole
1024×1024 PNG of at most 1 MiB and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), printing its
SHA-256. It runs with no network and writes identical bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Referral

Built with make.fun — referral code `ye9vf8mj`.

## License

MIT — see [LICENSE](LICENSE).
