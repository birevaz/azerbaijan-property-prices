#!/usr/bin/env bash
# Takes the month's figures from birev.az: every month filed, every place, as one CSV (PriceHistory on the site).
# Fails — and so commits nothing — when the file does not come or its header is not the one readers' code expects.
set -euo pipefail
cd "$(dirname "$0")/.."

url="https://birev.az/qiymetler/tarixce.csv"
header="period,filed_on,level,city,city_name_az,city_name_ru,city_name_en,place,place_name_az,place_name_ru,place_name_en,deal,category,median_price,price_unit,median_price_per_m2_azn,listings"
tmp="$(mktemp)"

curl -fsS --retry 3 --retry-delay 20 -A "birev-open-data/1.0 (+https://birev.az/qiymetler)" "$url" \
  | sed '1s/^\xEF\xBB\xBF//' > "$tmp"

first="$(head -n 1 "$tmp")"
if [ "$first" != "$header" ]; then
  echo "Unexpected header: $first" >&2
  exit 1
fi
rows=$(($(wc -l < "$tmp") - 1))
if [ "$rows" -lt 50 ]; then
  echo "Only $rows rows — not replacing the file" >&2
  exit 1
fi

mkdir -p data
mv "$tmp" data/birev_prices_monthly.csv
echo "data/birev_prices_monthly.csv: $rows rows"
