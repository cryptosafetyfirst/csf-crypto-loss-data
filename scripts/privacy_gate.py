#!/usr/bin/env python3
"""Fails (exit 1) if any published file contains a link, handle, e-mail, wallet address, tx hash or an unknown column."""
import csv, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
PAT = {'link': re.compile(r'https?://|www\.', re.I), 'handle': re.compile(r'(?<![\w.])@[A-Za-z0-9_]{2,}'),
       'email': re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+'), 'evm_address': re.compile(r'\b0x[a-fA-F0-9]{40}\b'),
       'tx_hash': re.compile(r'\b0x[a-fA-F0-9]{64}\b'), 'btc_address': re.compile(r'\b(bc1[a-z0-9]{25,59}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})\b')}
ALLOWED = {'csf_loss_cases_monthly.csv': ['month', 'type', 'pattern', 'source_kind', 'lure', 'outcome', 'cases'],
           'csf_loss_cases_by_month_and_type.csv': None}
bad = []
for f in (ROOT / 'data').rglob('*.csv'):
    rows = list(csv.reader(open(f, encoding='utf-8')))
    exp = ALLOWED.get(f.name, 'missing')
    if exp == 'missing': bad.append(f'{f}: file not in the allowed list')
    elif exp and rows[0] != exp: bad.append(f'{f}: unexpected columns {rows[0]}')
    for i, r in enumerate(rows):
        for cell in r:
            for k, p in PAT.items():
                if p.search(cell): bad.append(f'{f} row {i}: {k}')
if bad:
    print('PRIVACY GATE FAILED'); print('\n'.join(bad)); sys.exit(1)
print('privacy gate: OK')
