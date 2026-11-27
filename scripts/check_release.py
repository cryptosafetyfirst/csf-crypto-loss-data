#!/usr/bin/env python3
"""Consistency checks: patterns exist in taxonomy v3, totals reconcile, releases.json checksums match."""
import csv, json, hashlib, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
err = []
tax = {(r['type'], r['pattern']) for r in csv.DictReader(open(ROOT / 'reference/taxonomy_v3.csv', encoding='utf-8'))}
rows = list(csv.DictReader(open(ROOT / 'data/aggregates/csf_loss_cases_monthly.csv', encoding='utf-8')))
for r in rows:
    if (r['type'], r['pattern']) not in tax: err.append(f"pattern not in taxonomy v3: {r['type']}/{r['pattern']}")
    if int(r['cases']) < 1: err.append('count below 1')
bym = {}
for r in rows: bym[r['month']] = bym.get(r['month'], 0) + int(r['cases'])
for r in csv.DictReader(open(ROOT / 'data/aggregates/csf_loss_cases_by_month_and_type.csv', encoding='utf-8')):
    if int(r['total']) != bym.get(r['month'], 0): err.append(f"total mismatch {r['month']}")
rel = json.load(open(ROOT / 'releases.json'))
for f, h in rel[-1]['sha256'].items():
    if hashlib.sha256(open(ROOT / f, 'rb').read()).hexdigest() != h: err.append(f'checksum mismatch {f}')
if sum(bym.values()) != rel[-1]['cases']: err.append('case total differs from releases.json')
if err: print('\n'.join(err)); sys.exit(1)
print('release checks: OK', sum(bym.values()), 'cases')
