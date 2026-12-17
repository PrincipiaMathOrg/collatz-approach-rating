"""Read-only consistency checks for a clone, using the Python 3.10+ standard library."""
import csv
import hashlib
import json
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'docs'

def require(condition, message):
    if not condition:
        raise ValueError(message)

def rows(key):
    with (ROOT / (key + '.csv')).open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)

def keyed(name, key='id'):
    found = {}
    for row in rows(name):
        value = row[key]
        require(value and value not in found, f'{name} invalid or duplicate {value}')
        found[value] = row
    return found

def main():
    paths = set()
    for row in (ROOT / 'SHA256SUMS').read_text('ascii').splitlines():
        digest, name = row.split('  ', 1)
        path = (ROOT / name).resolve()
        require(path.is_relative_to(ROOT) and name not in paths, f'Invalid path {name}')
        with path.open('rb') as src:
            check = hashlib.sha256()
            for chunk in iter(lambda: src.read(1 << 20), b''):
                check.update(chunk)
        require(check.hexdigest() == digest, f'Checksum mismatch for {name}')
        paths.add(name)
    print(f'Checked {len(paths)} web edition files.')

    full = keyed('All-Z')
    all_rows = keyed('Criteria')
    estimates = keyed('Estimates')
    panel = keyed('Ratings', 'key')
    page = keyed('Print-locations')
    require(len(full) == 3173 and set(full) == {i for i,r in all_rows.items() if r['scope']=='full'}, 'Full implications')
    require(Counter(x['origin'] for x in full.values()) == {'explicit':2257,'implicit':916}, 'Origin split')
    require(len(estimates)==859 and set(estimates) <= set(full), 'Estimates')
    require(all(x['quantity'] and x['threshold'] and x['domain'] for x in estimates.values()), 'Estimate details')
    require(len(panel)==50 and set(page)==set(full)|set(panel), 'Panel or print index')
    for k, r in panel.items():
        require(set(r['criteria'].split()) <= set(all_rows), f'Panel references for {k}')
        mean = sum(Decimal(r[x]) for x in ('lean','local','paper')) / 3
        require(mean.quantize(Decimal('.01'),rounding=ROUND_HALF_UP)==Decimal(r['mean']), f'Mean for {k}')
    for title, column, ids in [('All-statements','sufficient_page',full),
                               ('Quantitative','estimate_page',estimates),
                               ('Collatz-review','review_page',panel)]:
        mapping = json.loads((ROOT/'tmp'/'pdfs'/(title+'-map.json')).read_text('utf-8-sig'))
        require(mapping['ids']=={k:int(page[k][column]) for k in ids}, f'Page index for {title}')
        print(f"{title}: {len(ids):,} entries across {mapping['pages']} pages.")
    print('All checks passed. This does not verify mathematical proofs.')

if __name__ == '__main__':
    main()
