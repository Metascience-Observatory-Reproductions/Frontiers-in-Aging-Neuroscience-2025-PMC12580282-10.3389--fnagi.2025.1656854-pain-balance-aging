"""Consistency checks on the transcribed supplementary Table_1.xlsx; no generator needed.
Compares the sheet with the paper's Table 1, Table 2 and Table 3 and with the paper's own
inclusion criteria and instrument ranges."""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob('*-pain-balance-aging.csv')), encoding='utf-8')))
N = len(rows)
num = lambda c: np.array([float(r[c]) for r in rows])
txt = lambda c: np.array([r[c] for r in rows])
NUMERIC = ['Age', 'BMI', 'Pain_Duration', 'Mini_Cog', 'GDS', 'PPT', 'NPRS', 'PCS', 'FRT',
           'Sway_Velocity', 'Sway_Area', 'ML_Sway', 'AP_Sway']
TABLE1 = {'Age': (74.23, 6.52), 'BMI': (26.41, 3.92), 'Pain_Duration': (38.75, 21.58), 'Mini_Cog': (3.47, 1.12),
          'GDS': (2.13, 1.05), 'PPT': (3.82, 1.04), 'NPRS': (5.26, 1.93), 'PCS': (21.34, 9.87), 'FRT': (22.45, 6.21),
          'Sway_Velocity': (3.42, 1.01), 'Sway_Area': (2.15, 0.88), 'ML_Sway': (1.46, 0.56), 'AP_Sway': (2.62, 0.71)}
print(f'rows in the sheet: {N}\n')

print('1. Mean and SD recomputed from the sheet vs the paper\'s Table 1 (mean +/- SD)')
n_diff = 0
for c in NUMERIC:
    x = num(c)
    m, s = x.mean(), x.std(ddof=1)
    pm, ps = TABLE1[c]
    same = round(m, 2) == pm and round(s, 2) == ps
    n_diff += not same
    print(f'   {c:14s} sheet {m:7.2f} +/- {s:5.2f}   Table 1 {pm:6.2f} +/- {ps:5.2f}   {"equal" if same else "differ"}')
print(f'   {13 - n_diff} of 13 columns have a sheet mean and SD equal to Table 1 at 2 decimals.\n')

print('2. Categorical counts: sheet vs Table 1, and Table 1 counts vs round(share x 136)')
T1C = {'Sex': {'Male': 52, 'Female': 84},
       'Pain_Location': {'Back': 45, 'Knee': 61, 'Generalized': 30},
       'Comorbidities': {'Diabetes': 34, 'Arthritis': 49, 'None': 53}}
SHARE = {'Sex': {'Male': .38, 'Female': .62}, 'Pain_Location': {'Back': .33, 'Knee': .45, 'Generalized': .22},
         'Comorbidities': {'Diabetes': .25, 'Arthritis': .36, 'None': .39}}
for c, d in T1C.items():
    v = txt(c)
    for k, t1 in d.items():
        print(f'   {c:14s} {k:12s} sheet {int((v == k).sum()):3d}   Table 1 {t1:3d}   round({SHARE[c][k]} x 136) = {int(round(SHARE[c][k] * N))}')
print()

print('3. Values outside what the instruments or the paper\'s own criteria allow')
pd_ = num('Pain_Duration')
print(f'   Pain_Duration < 0 months: {(pd_ < 0).sum()} rows (min {pd_.min():.2f})')
mc = num('Mini_Cog')
print(f'   Mini_Cog above 5 (the instrument\'s maximum): {(mc > 5).sum()}; below 0: {(mc < 0).sum()}; '
      f'below 3 (paper: inclusion needs Mini-Cog >= 3): {(mc < 3).sum()}; non-integer: {(mc != np.round(mc)).sum()} of {N}')
nprs = num('NPRS')
print(f'   NPRS outside 0-10: {((nprs < 0) | (nprs > 10)).sum()} (max {nprs.max():.2f}); non-integer: {(nprs != np.round(nprs)).sum()} of {N}')
gds, pcs, age = num('GDS'), num('PCS'), num('Age')
print(f'   GDS below 0: {(gds < 0).sum()}; non-integer: {(gds != np.round(gds)).sum()} of {N}')
print(f'   PCS non-integer: {(pcs != np.round(pcs)).sum()} of {N}')
print(f'   Age below 60 (paper: aged 60 or older): {(age < 60).sum()} (min {age.min():.2f})')
for c in NUMERIC:
    x = num(c)
    if (x < 0).any():
        print(f'   {c}: {(x < 0).sum()} negative values')
print()

print('4. Pairwise Pearson correlations among the 13 numeric columns (78 pairs)')
X = np.column_stack([num(c) for c in NUMERIC])
R = np.corrcoef(X, rowvar=False)
iu = np.triu_indices(13, 1)
r = R[iu]
t = r * np.sqrt((N - 2) / (1 - r ** 2))
p = 2 * stats.t.sf(abs(t), N - 2)
print(f'   largest |r| = {abs(r).max():.3f}; pairs with p < 0.05: {(p < 0.05).sum()} of 78 (about 4 expected if all were unrelated); '
      f'p < 0.001: {(p < 0.001).sum()}')
for k in np.argsort(p)[:3]:
    print(f'   smallest p: {NUMERIC[iu[0][k]]} vs {NUMERIC[iu[1][k]]}: r = {r[k]:.3f}, p = {p[k]:.4f}')
print()


def ols(y, cols):
    A = np.column_stack([np.ones(len(y))] + cols)
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    res = y - A @ b
    df = len(y) - A.shape[1]
    s2 = res @ res / df
    se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    return b, se, df, res @ res


print('5. Paper Table 2: sway velocity ~ PPT + NPRS + PCS + Mini-Cog + GDS (paper: R2 = 0.48, F(5, 130) = 24.15)')
y = num('Sway_Velocity')
names = ['PPT', 'NPRS', 'PCS', 'Mini_Cog', 'GDS']
paper_B = {'PPT': 0.47, 'NPRS': -0.36, 'PCS': -0.29, 'Mini_Cog': 0.33, 'GDS': -0.18}
b, se, df, sse = ols(y, [num(c) for c in names])
sst = ((y - y.mean()) ** 2).sum()
r2 = 1 - sse / sst
F = (r2 / 5) / ((1 - r2) / df)
print(f'   sheet: R2 = {r2:.3f}, F(5, {df}) = {F:.2f}, p = {stats.f.sf(F, 5, df):.3f}')
for i, c in enumerate(names):
    tt = b[i + 1] / se[i + 1]
    print(f'   {c:9s} sheet B = {b[i + 1]:7.3f} (SE {se[i + 1]:.3f}, p = {2 * stats.t.sf(abs(tt), df):.3f})   paper B = {paper_B[c]:5.2f}')
print()

print('6. Paper Table 3, rows 1-2')
dur = num('Pain_Duration')
chronic = (dur >= 3).astype(float)
print(f'   rows with Pain_Duration >= 3 months: {int(chronic.sum())}; < 3 months: {int(N - chronic.sum())}')
frt = num('FRT')
b, se, df, sse = ols(frt, [chronic, age, gds])
b0, _, df0, sse0 = ols(frt, [age, gds])
F = (sse0 - sse) / (sse / df)
mean_cov = np.array([age.mean(), gds.mean()])
adj = lambda g: b[0] + b[1] * g + b[2] * mean_cov[0] + b[3] * mean_cov[1]
print(f'   ANCOVA FRT ~ group + Age + GDS: F(1, {df}) = {F:.2f}, p = {stats.f.sf(F, 1, df):.3f}; adjusted means '
      f'chronic {adj(1):.2f}, acute {adj(0):.2f}   (paper: F = 9.45, p = 0.003; 20.45 vs 24.61)')
sa = num('Sway_Area')
b, se, df, sse = ols(sa, [dur, age, gds])
tt = b[1] / se[1]
print(f'   Sway_Area ~ Pain_Duration + Age + GDS: B = {b[1]:.4f} (SE {se[1]:.4f}), F = {tt ** 2:.2f}, p = {2 * stats.t.sf(abs(tt), df):.3f}'
      f'   (paper: B = 0.014 +/- 0.004, F = 11.78, p = 0.001)')
