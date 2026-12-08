# Danish e-bike prices, daily (Find Elcykel open price data)

## Dansk resumé

Åbne, daglige listepriser på elcykler og el-ladcykler hos danske cykelbutikker, fra 3. november 2026 og fremefter (denne udgave dækker 3. nov.–8. dec. 2026). Priserne hentes fra butikkernes egne produktsider og produktfeeds og tjekkes hver dag. Datasættet er det samme, som ligger bag prisindekset på <https://findelcykel.dk/prisindeks/>.

Vigtigt at vide: Udvalget er de butikker, Find Elcykel følger, ikke hele det danske marked. Det er listepriser, ikke handelspriser (rabatkoder, forhandling og leveringsomkostninger indgår ikke). Udvalget voksede fra 28 til 345 modeller i perioden, så de første dages medianer er ikke sammenlignelige med de seneste (se begrænsninger nedenfor). Licens: CC BY 4.0. Kildeangivelse: **Find Elcykel (findelcykel.dk/prisindeks/)**.

## What this is

Daily list prices for electric bikes and electric cargo bikes sold by Danish bike shops, collected by [Find Elcykel](https://findelcykel.dk/), a Danish e-bike comparison site. The data is the same as what the site publishes at <https://findelcykel.dk/prisindeks/> (price index) and <https://findelcykel.dk/prisindeks.csv> (raw price changes), here expanded to one row per model per day.

- **Period:** 2026-11-03 to 2026-12-08 (first release; collection started 3 November 2026 and continues daily).
- **Size:** 9,065 price rows, 345 models, 10 shops, 36 days.
- **Language:** column names and categories are Danish/ASCII; prices in Danish kroner (DKK), as listed by the shop (consumer prices).

## Files

| File | Content |
|---|---|
| `elcykelpriser-danmark-daglig.csv` | Long format: one row per model per day (the main dataset). |
| `prisindeks-daglig.csv` | Daily median price for e-bikes and for e-cargo bikes, plus number of models. |
| `modeller.csv` | One row per model: motor placement, battery size, first observation date. |
| `eksempel.py` | Small example that plots the daily median (standard library; matplotlib optional). |
| `datapackage.json` | Frictionless Data Package descriptor. |
| `CITATION.cff`, `.zenodo.json` | Citation / Zenodo metadata. |

## Columns

`elcykelpriser-danmark-daglig.csv`

| Column | Meaning |
|---|---|
| `dato` | Date (ISO 8601, `YYYY-MM-DD`). |
| `model` | Model name as listed by the shop. |
| `maerke` | Brand. |
| `type` | `city`, `trekking`, `mtb`, `sport` or `ladcykel` (electric cargo bike). |
| `butik` | Shop that lists the model. |
| `pris_kr` | List price in DKK on that date. |

`prisindeks-daglig.csv`

| Column | Meaning |
|---|---|
| `dato` | Date. |
| `median_elcykler_kr` | Median price (DKK) of all models except cargo bikes (`type` != `ladcykel`). |
| `antal_elcykler` | Number of models in that median. |
| `median_ladcykler_kr` | Median price (DKK) of electric cargo bikes (`type` = `ladcykel`). |
| `antal_ladcykler` | Number of models in that median. |

`modeller.csv`: `model`, `maerke`, `type`, `butik`, `motor` (`center`, `nav` = hub motor, empty = not stated), `batteri_wh` (battery capacity in Wh, empty = not stated), `foerste_maaling` (date of first observation). A model is identified by `model` + `butik`. Empty values mean the shops did not state it; nothing is estimated.

## Method

1. Prices are read from the shops' own product pages and product feeds and checked daily.
2. The site stores a price only when it changes. The daily file is built by carrying each model's last known price forward until the next change, starting on the model's first observation date. A model has no rows before it was first observed.
3. The median for a day is the median of all models with a price that day (the mean of the two middle values if the count is even, rounded to whole kroner). On 2026-12-08 this gives 21,499 DKK for e-bikes (316 models) and 29,249 DKK for e-cargo bikes (29 models), matching the figures on the website.
4. Speed pedelecs (not legal as ordinary e-bikes in Denmark) are not included. Affiliate links, internal identifiers and personal data are not part of the data.

## Limitations

- **Selection, not the whole market.** Only shops that Find Elcykel follows (currently 10) and only models in its catalogue.
- **List prices, not transaction prices.** Discount codes, negotiation, delivery and campaigns outside the shop's listed price are not captured. In-stock status is not recorded.
- **The catalogue grew during the period** (28 models on 3 Nov, 240 by 12 Nov, 345 by 8 Dec). The daily median therefore partly reflects which models were added, not only price changes. For a like-for-like comparison, use the same set of models over time (the site's index uses a fixed basket).
- **Only currently listed models.** Models that were later removed from the site are not in this release, so early days may be missing models that existed then.
- Short history: starts 3 November 2026. The site shows trend figures only after 28 days of data.
- Data is provided as is, without warranty.

## License and attribution

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Use freely, also commercially, with attribution:

> Find Elcykel (findelcykel.dk/prisindeks/)

## Where the daily version lives

The live, always up to date version is at <https://findelcykel.dk/prisindeks/>, with raw price changes at <https://findelcykel.dk/prisindeks.csv>. This repository/dataset is a snapshot that is refreshed monthly.

## Example

```
python3 eksempel.py
```
