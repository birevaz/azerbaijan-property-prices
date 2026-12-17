# Azerbaijan property prices — monthly medians by city, rayon and metro station

Median asking prices for flats, houses, land and offices in Azerbaijan, for sale and for rent, filed once a month by
[Birev](https://birev.az) — a property listings site in Azerbaijan. Baku is broken down by rayon (district) and by
metro station.

The same figures, live and with charts: [birev.az/qiymetler](https://birev.az/qiymetler)
([Baku](https://birev.az/qiymetler/baki)). On Kaggle:
[birevaz/azerbaijan-property-prices](https://www.kaggle.com/datasets/birevaz/azerbaijan-property-prices).
Azerbaijani: [README.az.md](README.az.md).

## Files

| File | What it is |
|---|---|
| `data/birev_prices_monthly.csv` | Every month filed, every place: one row a figure. UTF-8, comma-separated, header row. |

Updated on the 2nd of every month. A month's figures are worked out at 03:50 Baku time on its 1st; a group that
reaches 5 listings later in the month is filed on that day (`filed_on`). A filed figure is never changed: a past month
reads the same in every later version of the file, and a new month only adds rows.

## Columns

| Column | Meaning |
|---|---|
| `period` | The month, `YYYY-MM`. |
| `filed_on` | The day the figure was worked out, `YYYY-MM-DD`. |
| `level` | `country` (all of Azerbaijan), `city`, `district` (a rayon of the city) or `metro` (the area of a Baku metro station). |
| `city` | The city's slug, as in the site's addresses (`baki`, `sumqayit`, `gence`…). Empty for `country`. |
| `city_name_az`, `city_name_ru`, `city_name_en` | The city's name in Azerbaijani, Russian and English. |
| `place` | The rayon's or the station's slug. Empty for `country` and `city`. |
| `place_name_az`, `place_name_ru`, `place_name_en` | The rayon's or the station's name. |
| `deal` | `sale`, `rent` (a month's rent) or `daily_rent` (a night). |
| `category` | `apartment` (all flats), `apartment_new_building`, `apartment_old_building`, `house` (house or country house), `land`, `office`. A new-building flat counts both in `apartment` and in `apartment_new_building`. |
| `median_price` | The median asking price, whole manat. |
| `price_unit` | `AZN` for a sale, `AZN/month` for a rent, `AZN/night` for a daily rent. |
| `median_price_per_m2_azn` | The median asking price of 1 m², whole manat. Sales only; empty otherwise and for land. |
| `listings` | The number of listings the median is worked out from. |

Rayon and metro rows are for flats (`apartment`) only, for sale and for rent.

New columns, if any, are added at the end; none is renamed or removed.

## How the figures are made

- The listings published on birev.az at that moment with a price: the site's own listings and those it carries from
  other Azerbaijani listing sites. One listing counts once.
- The median, not the mean: a few luxury listings would pull an average up.
- A group is filed only when it has at least 5 listings.
- These are **asking prices**, not the prices homes were sold or let for.

## Known limits

- The history starts in November 2026.
- In November 2026 the site began carrying many more rents from other sites (Baku flats for rent: 663 listings filed for
  November, 1 545 for December), most of them cheap: the rent rows of those two months describe different samples.
  Compare rents from December 2026 on.
- A rayon or a station appears in a month only when it had 5 listings or more.

## Licence

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
Use, share and adapt the data, also commercially, with credit and a link:

> Source: Birev, [birev.az/qiymetler](https://birev.az/qiymetler)

## Contact

info@birev.az · [birev.az](https://birev.az)
