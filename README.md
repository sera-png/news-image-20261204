# news-image-20261204

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/sera-png/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/sera-png/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A [make.fun](https://make.fun/bounty/news-image-20261204) bounty entry: sum up the
world's news of Friday 4 December 2026 in one image.

## What it does

`main.ts` (Node 22, standard library only) copies the image held in this
repository, `entry.png`, to `/output/entry.png` byte for byte — no network,
no randomness, so repeated runs write identical bytes.

## The image

A one-page news summary, drawn programmatically with Python/PIL from
reports published on 4 December 2026:

1. **India** — Parliament passes the women's reservation bills
   (Constitution (132nd Amendment) Bill and delimitation bills; Rajya Sabha
   177–65).
2. **Middle East** — Iran vows to break the US naval blockade on its oil
   exports through the Strait of Hormuz.
3. **Technology** — Nvidia chief Jensen Huang grilled in the US Senate over
   China chip-export rules; says AI chips were likely smuggled into China.
4. **Climate** — The WMO calls the 2026–27 El Niño the strongest since
   1950; November was the first month past 2°C of warming.
5. **Africa** — The UAE withdraws from the international Quad on Sudan.
6. **Turkey** — A magnitude 5.5 earthquake strikes Çorum province.

Plus an "Also today" strip: the UN's $2.8bn Horn of Africa hunger appeal,
Gukesh's game-7 draw at the World Chess Championship, and Newcastle's 2–1
win over Manchester United.

Sources: AP, Reuters, The Hindu, WMO, Jagran Josh.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
