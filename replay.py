"""Regenerate the participant table (supplementary Table_1.xlsx) of Alshahrani & Reddy 2025
with one seeded NumPy program and compare every cell with the published value.

One seed (42), 16 columns drawn in the order of the spreadsheet's columns:
  numeric columns : np.random.normal(mean, sd, 136), where mean and sd are the values printed in
                    the paper's Table 1, rounded to 2 decimals
  categorical     : np.random.choice(labels, 136, p=...), where p is the share printed in Table 1

Writes compare.csv (published, generated = exact output, diff = published - generated) and exits
non-zero unless every cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = next(HERE.glob('*-pain-balance-aging.csv'))
N = 136

# column, kind, parameters   (parameters are those printed in Table 1 of the paper)
PLAN = [
    ('Age',           'normal', (74.23, 6.52)),
    ('Sex',           'choice', (['Male', 'Female'], [0.38, 0.62])),
    ('BMI',           'normal', (26.41, 3.92)),
    ('Pain_Duration', 'normal', (38.75, 21.58)),
    ('Pain_Location', 'choice', (['Back', 'Knee', 'Generalized'], [0.33, 0.45, 0.22])),
    ('Mini_Cog',      'normal', (3.47, 1.12)),
    ('GDS',           'normal', (2.13, 1.05)),
    ('Comorbidities', 'choice', (['Diabetes', 'Arthritis', 'None'], [0.25, 0.36, 0.39])),
    ('PPT',           'normal', (3.82, 1.04)),
    ('NPRS',          'normal', (5.26, 1.93)),
    ('PCS',           'normal', (21.34, 9.87)),
    ('FRT',           'normal', (22.45, 6.21)),
    ('Sway_Velocity', 'normal', (3.42, 1.01)),
    ('Sway_Area',     'normal', (2.15, 0.88)),
    ('ML_Sway',       'normal', (1.46, 0.56)),
    ('AP_Sway',       'normal', (2.62, 0.71)),
]

rs = np.random.RandomState(42)
GEN = {}
BOUNDS = {}   # per categorical column: (largest draw below, cumulative probability used, smallest draw above) per boundary
for col, kind, par in PLAN:
    if kind == 'normal':
        GEN[col] = par[0] + par[1] * rs.standard_normal(N)   # = np.random.normal(mean, sd, N)
    else:
        labels, p = par
        cdf = np.cumsum(p)
        cdf /= cdf[-1]
        u = rs.random_sample(N)                               # = what np.random.choice(labels, N, p=p) uses
        idx = cdf.searchsorted(u, side='right')
        GEN[col] = np.array(labels)[idx]
        BOUNDS[col] = [(float(u[idx <= k].max()), float(cdf[k]), float(u[idx > k].min())) for k in range(len(labels) - 1)]

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
assert len(rows) == N
out = [{'Row': r['Row']} for r in rows]
tally = {}
for col, kind, _ in PLAN:
    ok = 0
    for i, r in enumerate(rows):
        g = GEN[col][i]
        if kind == 'normal':
            pub = float(r[col])
            g = float(g)
            same = round(g, 2) == pub                          # printed = generated rounded to 2 decimals
            d = pub - g
            out[i][f'{col}_published'] = r[col]
            out[i][f'{col}_generated'] = repr(g)
            out[i][f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        else:
            pub = r[col]
            same = pub == str(g)
            out[i][f'{col}_published'] = pub
            out[i][f'{col}_generated'] = str(g)
            out[i][f'{col}_diff'] = ''
        ok += same
    tally[col] = ok

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

total = 0
for col, kind, _ in PLAN:
    print(f'{col}: {tally[col]} of {N} cells reproduced')
    total += tally[col]
print('\nCategory boundaries: largest draw below < cumulative probability used < smallest draw above')
for col, bl in BOUNDS.items():
    print(f'  {col}: ' + '; '.join(f'{lo:.4f} < {c:.2f} < {hi:.4f}' for lo, c, hi in bl))
print(f'\n{total} of {N * len(PLAN)} cells reproduced ({sum(1 for _, k, _ in PLAN if k == "normal")} numeric and '
      f'{sum(1 for _, k, _ in PLAN if k == "choice")} categorical columns).')
sys.exit(0 if total == N * len(PLAN) else 1)
