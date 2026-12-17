#!/usr/bin/env python3
"""Writes dataset-metadata.json (Kaggle's description of the data set) from README.md, so the two never disagree.
The Kaggle page was filled by hand from it on 18.12.2026 (the data set pulls the CSV from GitHub weekly); after a README
change paste the new description there, or push it with `kaggle datasets metadata` and a key.
Run after any change to README.md: python3 scripts/kaggle-metadata.py"""
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
md = (root / 'README.md').read_text()

# Kaggle shows the title itself, the file at the top level, and has no README.az.md beside it.
desc = md.split('\n', 2)[2]
desc = desc.replace(' On Kaggle:\n[birevaz/azerbaijan-property-prices](https://www.kaggle.com/datasets/birevaz/azerbaijan-property-prices).\nAzerbaijani: [README.az.md](README.az.md).',
                    ' The file and its history are also on GitHub:\n[birevaz/azerbaijan-property-prices](https://github.com/birevaz/azerbaijan-property-prices).')
desc = desc.replace('`data/birev_prices_monthly.csv`', '`birev_prices_monthly.csv`')

types = {'median_price': 'integer', 'median_price_per_m2_azn': 'integer', 'listings': 'integer', 'filed_on': 'datetime'}
fields = []
for names, meaning in re.findall(r'^\| `([^|]+?)` \| (.+?) \|$', md, re.M):
    for name in (n.strip(' `') for n in names.split(',')):
        if not name.startswith('data/'):
            fields.append({'name': name, 'description': meaning, 'type': types.get(name, 'string')})

header = (root / 'scripts' / 'update.sh').read_text().split('header="', 1)[1].split('"', 1)[0].split(',')
assert [f['name'] for f in fields] == header, 'README.md columns differ from the header update.sh expects'

meta = {
    'title': 'Azerbaijan Property Prices by District and Metro',
    'subtitle': 'Monthly median asking prices for sale and rent in Azerbaijan, from birev.az',
    'id': 'birevaz/azerbaijan-property-prices',
    'licenses': [{'name': 'CC-BY-4.0'}],
    'keywords': ['real estate', 'housing', 'economics', 'tabular'],
    'description': desc,
    'resources': [{
        'path': 'birev_prices_monthly.csv',
        'description': 'Every month filed, every place: one row a figure.',
        'schema': {'fields': fields},
    }],
}
assert 6 <= len(meta['title']) <= 50 and 20 <= len(meta['subtitle']) <= 80
(root / 'dataset-metadata.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')
print('dataset-metadata.json:', len(fields), 'columns')
