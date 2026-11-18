# Reproducing data in "Translational insights into pain mechanisms and balance impairments in aging: a cross-sectional study" with a random number generator

**Summary**

- All **2,176 of 2,176** cells of the paper's supplementary participant table (`Table_1.xlsx`: 136 rows, 16 columns) are reproduced by one NumPy program: 13 numeric columns (1,768 cells, equal after rounding to 2 decimals) and 3 categorical columns (408 labels).
- The recipe is `np.random.seed(42)`, then the columns in spreadsheet order: `np.random.normal(mean, sd, 136)` for numeric columns and `np.random.choice(labels, 136, p=...)` for Sex, Pain_Location and Comorbidities. The stream has no gaps.
- The means, SDs and proportions passed to the generator are the ones printed in the paper's Table 1, not the statistics of the spreadsheet itself: the sheet's mean and SD equal the printed ones in 0 of 13 columns, and its category counts differ from Table 1's in 7 of 8 categories.
- The paper presents the table as the characteristics of 136 recruited older adults and does not say that any value was simulated.
- A regression and an ANCOVA recomputed from the sheet do not give the statistics the paper reports (e.g. R² = 0.034 against the reported 0.48).

## Paper

M. S. Alshahrani and R. S. Reddy, "Translational insights into pain mechanisms and balance impairments in aging: a cross-sectional study", *Frontiers in Aging Neuroscience* 17 (2025), article 1656854.
DOI: [10.3389/fnagi.2025.1656854](https://doi.org/10.3389/fnagi.2025.1656854) · Europe PMC: [PMC12580282](https://europepmc.org/article/PMC/PMC12580282)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table or Dataset

The Results refer to the file: "Additional descriptive characteristics are provided in Supplementary Table 1." The supplementary `Table_1.xlsx` (sheet `Sheet1`) has one row per participant (spreadsheet rows 2–137) and 16 columns: Age, Sex, BMI, Pain_Duration, Pain_Location, Mini_Cog, GDS, Comorbidities, PPT, NPRS, PCS, FRT, Sway_Velocity, Sway_Area, ML_Sway, AP_Sway. `Frontiers-in-Aging-Neuroscience-2025-PMC12580282-10.3389--fnagi.2025.1656854-pain-balance-aging.csv` is a transcription with a `Row` column holding the spreadsheet row.

What the paper says the participants are:

- Abstract (Methods): "A cross-sectional study was conducted involving 136 older adults (mean age = 74.23 ± 6.52 years)."
- Section 2.3: "Individuals were recruited consecutively using convenience sampling based on their willingness and eligibility to participate."
- Table 1 caption: "Demographic and clinical characteristics of participants (n = 136)." It prints "Mean ± SD or n (%)" for each variable.
- Data availability: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementary material."

## Finding

```python
import numpy as np
np.random.seed(42)
age           = np.random.normal(74.23, 6.52, 136)
sex           = np.random.choice(['Male', 'Female'], 136, p=[0.38, 0.62])
bmi           = np.random.normal(26.41, 3.92, 136)
pain_duration = np.random.normal(38.75, 21.58, 136)
pain_location = np.random.choice(['Back', 'Knee', 'Generalized'], 136, p=[0.33, 0.45, 0.22])
mini_cog      = np.random.normal(3.47, 1.12, 136)
gds           = np.random.normal(2.13, 1.05, 136)
comorbidities = np.random.choice(['Diabetes', 'Arthritis', 'None'], 136, p=[0.25, 0.36, 0.39])
ppt, nprs, pcs, frt = (np.random.normal(m, s, 136) for m, s in
                       [(3.82, 1.04), (5.26, 1.93), (21.34, 9.87), (22.45, 6.21)])
# then Sway_Velocity (3.42, 1.01), Sway_Area (2.15, 0.88), ML_Sway (1.46, 0.56), AP_Sway (2.62, 0.71)
# the sheet shows each numeric draw rounded to 2 decimals
```

- Each numeric column is the generator's draw rounded to two decimals. The means and SDs are the "Mean ± SD" printed in Table 1 (for example Age 74.23 ± 6.52, Pain duration 38.75 ± 21.58).
- Each categorical column uses the share printed in Table 1 as its probability, with the labels in the order Table 1 lists them (male/female; back/knee/generalized; diabetes/arthritis/none). The probabilities are 0.38/0.62, 0.33/0.45/0.22 and 0.25/0.36/0.39. They are the Table 1 percentages rounded to whole numbers (38.24% → 0.38, 33.09% → 0.33, etc.).
- The columns follow the spreadsheet's order, so the categorical columns sit between the numeric ones; there are no gaps in the stream.
- No numeric column is clipped: the sheet contains negative pain durations, Mini-Cog scores above 5 and an NPRS above 10 (supporting observation 3), as unclipped normal draws would.
- The paper does not say that any value was simulated. Its only sentence about randomness concerns measurement error (Section 2.6): "To improve measurement reliability and reduce random error, three consecutive readings were obtained with a rest interval of 30 s between trials."

Run `python replay.py`. It prints one line per column and ends with:

```
2176 of 2176 cells reproduced (13 numeric and 3 categorical columns).
```

## Published vs generated values

Published values from `Table_1.xlsx`; generated values are the program's output rounded to 2 decimals (`compare.csv` holds the exact output and the difference for all 16 columns and 136 rows). Ten of 16 columns are shown.

<table>
<tr><th rowspan="2">Row</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">BMI</th><th colspan="2">Pain_Duration</th><th colspan="2">Pain_Location</th><th colspan="2">Mini_Cog</th><th colspan="2">GDS</th><th colspan="2">Comorbidities</th><th colspan="2">PPT</th><th colspan="2">NPRS</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>2</td><td>77.47</td><td>77.47</td><td>Female</td><td>Female</td><td>28.39</td><td>28.39</td><td>86.01</td><td>86.01</td><td>Generalized</td><td>Generalized</td><td>3.53</td><td>3.53</td><td>3.34</td><td>3.34</td><td>Diabetes</td><td>Diabetes</td><td>3.88</td><td>3.88</td><td>6.41</td><td>6.41</td></tr>
<tr><td>3</td><td>73.33</td><td>73.33</td><td>Male</td><td>Male</td><td>29.8</td><td>29.80</td><td>21.31</td><td>21.31</td><td>Generalized</td><td>Generalized</td><td>4.7</td><td>4.70</td><td>1.39</td><td>1.39</td><td>None</td><td>None</td><td>3.15</td><td>3.15</td><td>6.61</td><td>6.61</td></tr>
<tr><td>4</td><td>78.45</td><td>78.45</td><td>Male</td><td>Male</td><td>21.7</td><td>21.70</td><td>20.63</td><td>20.63</td><td>Generalized</td><td>Generalized</td><td>1.57</td><td>1.57</td><td>2.09</td><td>2.09</td><td>None</td><td>None</td><td>4.55</td><td>4.55</td><td>4.69</td><td>4.69</td></tr>
<tr><td colspan="21">… rows 5–135 in compare.csv …</td></tr>
<tr><td>136</td><td>68.24</td><td>68.24</td><td>Male</td><td>Male</td><td>29.83</td><td>29.83</td><td>33.59</td><td>33.59</td><td>Back</td><td>Back</td><td>6.34</td><td>6.34</td><td>3.4</td><td>3.40</td><td>None</td><td>None</td><td>5.06</td><td>5.06</td><td>3.15</td><td>3.15</td></tr>
<tr><td>137</td><td>84.34</td><td>84.34</td><td>Female</td><td>Female</td><td>27.13</td><td>27.13</td><td>19.16</td><td>19.16</td><td>Generalized</td><td>Generalized</td><td>3.36</td><td>3.36</td><td>1.27</td><td>1.27</td><td>None</td><td>None</td><td>2.54</td><td>2.54</td><td>4.65</td><td>4.65</td></tr>
</table>

## Supporting observations

`python checks.py` prints all of these.

1. **Table 1 holds the generator's parameters, not the sheet's statistics.** The sheet's own mean ± SD differs from Table 1 in 13 of 13 numeric columns at 2 decimals (Age: sheet 73.74 ± 6.17, Table 1 74.23 ± 6.52; FRT: 23.57 ± 6.45 against 22.45 ± 6.21).
2. **Table 1's counts are the probabilities times 136.** Table 1's 52/84, 45/61/30 and 34/49/53 equal round(share × 136) in all 8 categories. The sheet has 50/86, 40/61/35 and 38/42/56, so it matches Table 1 in 1 of 8 categories (Knee, 61).
3. **Values outside the instruments' ranges.** 4 rows have a negative Pain_Duration (minimum −10.93 months); 11 Mini_Cog values are above 5 and 49 below 3, although Section 2.3 gives "a Mini-Cog score of ≥3" as an inclusion criterion; one NPRS is 10.24 on a 0–10 scale; one Age is 57.15 although "Eligible participants were aged 60 years or older"; PCS has 2 and Sway_Area 1 negative values; Mini_Cog, NPRS, GDS and PCS are integer-scored instruments, yet 135, 136, 136 and 136 of 136 values are non-integers.
4. **Uncorrelated columns.** Of the 78 pairs among the 13 numeric columns, 1 has p < 0.05 (PCS vs AP_Sway, r = −0.306); the next-largest |r| is 0.167. About 4 would be expected at p < 0.05 if the columns were unrelated.
5. **Table 2 does not follow from the sheet.** Regressing Sway_Velocity on PPT, NPRS, PCS, Mini-Cog and GDS in the sheet gives R² = 0.034, F(5, 130) = 0.91, p = 0.475; Table 2's footnote states "R2 = 0.48, F(5, 130) = 24.15, p < 0.001". No coefficient in the sheet is significant at 0.05 (PPT B = 0.135, p = 0.117; paper B = 0.47).
6. **Table 3 does not follow from the sheet.** With 129 rows of Pain_Duration ≥ 3 months and 7 below, the ANCOVA of FRT on group, Age and GDS gives F(1, 132) = 1.96, p = 0.163 (paper: F = 9.45, p = 0.003). Sway_Area on Pain_Duration, Age and GDS gives B = 0.0021 (SE 0.0033), p = 0.529 (paper: B = 0.014 ± 0.004, p = 0.001). The specification follows Section 2.8 (adjustment for Age and GDS).

## Not explained

- How the generated table reached the supplementary file, and why Table 1's means, SDs and proportions are also the generator's parameters.
- Why the paper's Table 2 and Table 3 statistics differ from what the sheet gives (observations 5–6). They could come from other data, or from a different analysis specification than the one recomputed here.
- The category probabilities are not uniquely identified: any cumulative value inside the interval that `replay.py` prints for each boundary gives the same labels. The two-decimal values consistent with Table 1's percentages were used.

## Open checks

- Whether the authors hold different, real participant-level data (the supplementary file is the only dataset linked by the article).
- Whether an earlier report by the same authors contains this cohort's table; none was searched for.

## Technical notes

- `np.random.choice(labels, 136, p=...)` consumes 136 uniform doubles (two 32-bit words each) and compares them with the cumulative probabilities (`searchsorted(..., side='right')`); `replay.py` does exactly this with `random_sample`. `np.random.normal(mean, sd, 136)` is `mean + sd * z`, with `z` from the legacy polar-method normal generator.
- The generator-details section below counts positions in the normal stream of each numeric column separately (Age 0–135, BMI 242–377, Pain_Duration 378–513, Mini_Cog 628–763, GDS 764–899, PPT 1002–1137, ...). The skipped stretches (136–241, 514–627, 900–1001) are the three `choice` calls of the program above.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

**Both authors of this paper (Mastour Saeed Alshahrani, Ravi Shankar Reddy; King Khalid University is named in the XML of each):**
- [PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al., PLOS ONE 2024. Seed 0, `normal(mean, sd, 62)` per column, Table 1/2 values as parameters.
- [Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al., Front. Public Health 2024. Seed 0, `normal(mean, sd, 384)` per column in sheet order.
- [PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm): Reddy et al., PeerJ 2024. Seed 0, normal and uniform-threshold columns in sheet order.
- [Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al., Front. Psychiatry 2025. The same recipe as here: seed 42, `normal` and `choice(..., p=...)` columns drawn in sheet order with no gaps.
- [PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain): Reddy et al., PeerJ 2025. Seed 42, one `normal(mean, sd, 136)` per column; also 136 rows.
- [Frontiers-in-Medicine-2026-PMC13079371-10.3389--fmed.2026.1743180-rotator-cuff-physical-therapy](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13079371-10.3389--fmed.2026.1743180-rotator-cuff-physical-therapy): Raizah et al., Front. Med. 2026. Seed 42, `normal` and `choice` blocks in column order.

**Shared author Ravi Shankar Reddy only (King Khalid University affiliation in each XML):**
- [J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al., JOSR 2025. Seed 0, `normal(mean, sd, 82)` blocks.
- [J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza et al., JOSR 2025. Seed 0, `normal(mean, sd, 72)` blocks.
- [J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al., JOSR 2025. Seed 42, normal and binary columns.
- [PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al., PLOS One 2025. Seed 42, `normal(mean, sd, 30)` blocks.
- [Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al., Front. Bioeng. 2025. Seed 42, `normal(mean, sd, 54)` blocks.
- [Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests): Alhefzi et al., Front. Bioeng. 2026. Seed 42, `normal(mean, sd, 43)` blocks.
- [Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al., Front. Med. 2026. Seed 42, `normal` plus `choice` for Sex and side.
- [Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13050852-10.3389--fmed.2026.1772639-knee-oa-falls-performance): Alkhamis et al., Front. Med. 2026. Seed 42, standardised normal blocks.
- [Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al., Front. Aging Neurosci. 2025. Seed 42, `normal(mean, sd, 66)` blocks without gaps.
- [Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al., Front. Neurol. 2025. Seed 42, normal and binary cells.
- [Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al., Front. Pediatr. 2025. Seed 42, `normal(mean, sd, 30)` blocks.
- [Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani A., Reddy R., Ravi S., Front. Public Health 2025. Seed 42, `normal` plus `choice(..., p=...)`, Table 1 as parameters.
- Related flagged paper (no reproduction repo yet): Kardm et al., Front. Public Health 2026, doi:10.3389/fpubh.2026.1689311; shared author Ravi Shankar Reddy (King Khalid University).

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(74.23, 6.52, 136)` | — | 0–135 | 136 of 136 |
| F1B2 | Table_1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(26.41, 3.92, 378)` | — | 242–377 | 136 of 136 |
| F1B3 | Table_1.xlsx [Sheet1], column 'Pain_Duration' | `np.random.seed(42)`, then `np.random.normal(38.75, 21.58, 514)` | — | 378–513 | 136 of 136 |
| F1B4 | Table_1.xlsx [Sheet1], column 'Mini_Cog' | `np.random.seed(42)`, then `np.random.normal(3.47, 1.12, 764)` | — | 628–763 | 136 of 136 |
| F1B5 | Table_1.xlsx [Sheet1], column 'GDS' | `np.random.seed(42)`, then `np.random.normal(2.13, 1.05, 900)` | — | 764–899 | 136 of 136 |
| F1B6 | Table_1.xlsx [Sheet1], column 'PPT' | `np.random.seed(42)`, then `np.random.normal(3.82, 1.04, 1138)` | — | 1002–1137 | 136 of 136 |
| F1B7 | Table_1.xlsx [Sheet1], column 'NPRS' | `np.random.seed(42)`, then `np.random.normal(5.26, 1.93, 1274)` | — | 1138–1273 | 136 of 136 |
| F1B8 | Table_1.xlsx [Sheet1], column 'PCS' | `np.random.seed(42)`, then `np.random.normal(21.34, 9.87, 1410)` | — | 1274–1409 | 136 of 136 |
| F1B9 | Table_1.xlsx [Sheet1], column 'FRT' | `np.random.seed(42)`, then `np.random.normal(22.45, 6.21, 1546)` | — | 1410–1545 | 136 of 136 |
| F1B10 | Table_1.xlsx [Sheet1], column 'Sway_Velocity' | `np.random.seed(42)`, then `np.random.normal(3.42, 1.01, 1682)` | — | 1546–1681 | 136 of 136 |
| F1B11 | Table_1.xlsx [Sheet1], column 'Sway_Area' | `np.random.seed(42)`, then `np.random.normal(2.15, 0.88, 1818)` | — | 1682–1817 | 136 of 136 |
| F1B12 | Table_1.xlsx [Sheet1], column 'ML_Sway' | `np.random.seed(42)`, then `np.random.normal(1.46, 0.56, 1954)` | — | 1818–1953 | 136 of 136 |
| F1B13 | Table_1.xlsx [Sheet1], column 'AP_Sway' | `np.random.seed(42)`, then `np.random.normal(2.62, 0.71, 2090)` | — | 1954–2089 | 136 of 136 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Frontiers-in-Aging-Neuroscience-2025-PMC12580282-10.3389--fnagi.2025.1656854-pain-balance-aging.csv` | the supplementary `Table_1.xlsx`, transcribed (136 rows, 16 columns) |
| `replay.py` | regenerates every cell with NumPy and compares; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published, generated (exact) and difference for every cell |
| `checks.py` | consistency checks that need no generator (supporting observations 1–6) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local copies of the article PDF and `Table_1.xlsx`; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declare that financial support was received for the research and/or publication of this article. This work was supported by the Deanship of Research and Graduate Studies, King Khalid University, grant number RGP. 2/22/46."
