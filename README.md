# The Day in Four Acts (v2b)

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ayangg88/news-image-20261203-v2b/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single broadsheet-style image that compresses Thursday 3 December 2026
into four horizontal bands, one per theme, with three evenly sized story
cards in each band — twelve news groups in total, laid out so the whole day
reads top to bottom in one glance, under a slim masthead dated
"Thursday 3 December 2026".

## The four bands

- **Losses** — the day's farewells: Warren Buffett dies aged 96 (he died
  1 December, having pledged more than 99% of his roughly $158bn fortune);
  Michael Caine dies aged 93; and a bus crash in Myanmar kills at least 24
  people, students and staff among them.
- **War & Diplomacy** — Russian strikes hit Kyiv for a third straight day
  (the Oasis mall and Obolon district: 5 killed, 20 in hospital); Kim Jong
  Un wraps up his first state visit to China (meetings with Xi in Beijing
  and Tianjin, returning by armoured train via Dandong); and a strike on a
  Gaza clinic kills two MSF staff while downpours flood the Strip.
- **Planet** — the strongest El Niño on record (the UN: since records began
  in 1950); a magnitude 7.5 quake in Alaska and a magnitude 6.8 quake in
  Mexico, with a tsunami warning issued; and 41 elephants die in Botswana
  after a water pump fails in the Central Kalahari.
- **Money & Culture** — Nvidia chips are smuggled to China as Jensen Huang
  faces a Senate panel; Jannik Sinner is set for knee surgery and is
  doubtful for the Australian Open; and Pantone names "Aqua Splash" its
  2027 Colour of the Year.

## The image

- Format: 1024x1024 PNG, 188804 bytes
- SHA-256: `ecc2226e41d84e57ac3be37e02061f1a4691a5585062f1e8afaac5a17a7bfd02`

The artwork is shipped as `entry.png` and reproduced exactly by `main.py`:
it copies the file byte for byte, checks the dimensions, the 1 MiB ceiling
and the SHA-256 above, then writes it to the output directory. No network,
no re-encoding — every run yields identical bytes.

## Reproduce

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Referral

Referral code: `ye9vf8mj`

## Licence

MIT — see [LICENSE](LICENSE).
