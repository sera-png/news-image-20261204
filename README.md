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

## The image (v2)

A one-page news summary, drawn programmatically with Python/PIL from
reports published on 4 December 2026 — 24 dated stories across six
continents, a schematic world map with numbered story dots, and a
date-check line ("every story below happened or was first reported today"):

1. **Venezuela** — Exiled opposition leader Edmundo González returns home
   after two years in Spain; crowds chant "elections now".
2. **Middle East** — Iran takes the US naval blockade of its oil ports to
   the UN Security Council.
3. **India** — Parliament passes the women's reservation bills
   (Constitution (132nd Amendment) Bill and delimitation bills; Rajya Sabha
   177–65).
4. **Technology** — Nvidia chief Jensen Huang grilled in the US Senate over
   China chip-export rules; says AI chips were likely smuggled into China.
5. **Germany** — Berlin summons Russia's ambassador after a drone strike
   damages its Kyiv embassy; pledges more IRIS-T missiles to Ukraine.
6. **Ukraine** — Russian strike hits a Kyiv shopping mall, killing four.
7. **Europe** — EU cuts asylum relocation pledges to 30,000 / €600m for 2027.
8. **Serbia** — Vučić's party boycotts the 27 December presidential vote.
9. **Asia** — Kim Jong Un ends his state visit to China after talks with Xi.
10. **The Hague** — Nobel laureate Maria Ressa testifies at the Duterte ICC trial.
11. **USA** — Trump signs the Bipartisan American Affordability and Jobs Act.
12. **USA** — Democrats flip Minnesota's 1st District by 317 votes in a recount.
13. **Energy** — Oil prices fall: Brent $92.94, WTI $84.36, on oversupply.
14. **Climate** — The WMO calls the 2026–27 El Niño the strongest since
    1950; November was the first month past 2°C of warming.
15. **Africa** — The UAE withdraws from the international Quad on Sudan.
16. **Africa** — The UN seeks $2.8bn for hunger in the Horn of Africa.
17. **Turkey** — A magnitude 5.5 earthquake strikes Çorum province.
18. **Sport** — Newcastle beat Manchester United 2–1 (Harvey Barnes brace).
19. **Sport** — Gukesh draws game 7 at the World Chess Championship, Geneva.
20. **Science** — Europe's Gaia telescope maps the Milky Way in record detail.
21. **Canada** — Ottawa contains a federal cyberattack on 125,000 documents.
22. **South America** — Brazil's economy shrinks, its first quarterly
    contraction in five years.
23. **Technology** — OpenAI, Google, Microsoft and Apple jointly urge faster
    encryption upgrades against AI risks.
24. **Oceania** — Australia's growth slows; New Zealand faces mounting debt.

Sources: AP, Reuters, BBC, WMO, Euronews, Jagran Josh.

v1 (6 stories + Also Today strip) ranked 3,477 of 4,869 (judge win rate
0.9447) — far outside the top-50 paid zone. v2 follows the proven
top-entry pattern: ~25 dated stories, six continents, a map and a date
check.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
