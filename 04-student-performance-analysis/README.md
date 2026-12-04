# 04 · Student performance analysis

**Context:** A university's Academic Affairs team wants to understand how study habits and learning modality relate to final exam scores (1,000 students).

**Data:** `data/student_scores.csv` with columns id, score (0–100), hours_studied (weekly), section (A–D), study_method (Online / In-person / Hybrid)

## Descriptive statistics
| Mean | Median | Mode | SD (sample) | Min | Max |
|---|---|---|---|---|---|
| 73.9 | 75 | 78 | 9.58 | 44 | 100 |

Scores are roughly bell-shaped with a slight left skew: most students score 70–80.

![Score histogram](outputs/figures/score_histogram.png)

## Study hours vs score
Weekly study hours and exam score are **strongly positively correlated (Pearson r = 0.80)**. Students studying about 8 hours a week score around 50; those studying 20 hours score around 95. This is an association, not proof that studying more causes higher scores.

![Hours vs score](outputs/figures/scatter_hours_studied_vs_score.png)

## Group comparisons (`outputs/tables/`)
- `score_by_section.csv`: mean and population SD by section. Section C is lowest (72.97) and least variable (SD 8.67).
- `section_by_study_method_crosstab.csv`: In-person is the most common modality in every section (618 of 1,000 students).
- `students_sectionC_online_score80plus.csv`: only 6 of 51 Section C online students scored 80 or above.

## How to run
```bash
python scripts/analyze_student_scores.py     # tables
python scripts/histogram_score.py            # histogram
python scripts/scatter_hours_vs_score.py     # scatter + correlation
```
