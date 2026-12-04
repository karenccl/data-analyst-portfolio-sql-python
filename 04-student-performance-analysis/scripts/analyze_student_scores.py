"""
analyze_student_scores.py
Profile the student performance data (1,000 students).

Outputs (outputs/tables/):
- students_sectionC_online_score80plus.csv : section C, Online, score >= 80
- score_descriptive_stats.csv              : mean, mode, median, SD, variance, min, max
                                             (sample SD / variance, n - 1)
- score_by_section.csv                     : mean and population SD of score per section
- section_by_study_method_crosstab.csv     : student counts by section x study method
"""
from pathlib import Path
import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
OUT = PROJECT / "outputs" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(PROJECT / "data" / "student_scores.csv")

# 1) Filter: section C, Online, score >= 80
subset = df[(df["section"] == "C") & (df["study_method"] == "Online") & (df["score"] >= 80)]
subset.to_csv(OUT / "students_sectionC_online_score80plus.csv", index=False)

# 2) Descriptive statistics for score
s = df["score"]
stats = pd.DataFrame({
    "statistic": ["Mean", "Mode", "Median", "Standard deviation", "Variance", "Minimum", "Maximum"],
    "value": [s.mean(), s.mode().iloc[0], s.median(), s.std(ddof=1), s.var(ddof=1), s.min(), s.max()],
})
stats["value"] = stats["value"].round(2)
stats.to_csv(OUT / "score_descriptive_stats.csv", index=False, float_format="%g")

# 3) Mean and population SD by section
by_section = (df.groupby("section")["score"]
                .agg(mean_score="mean", std_score=lambda x: x.std(ddof=0))
                .round(2).reset_index())
by_section.to_csv(OUT / "score_by_section.csv", index=False)

# 4) Cross-tab: section x study_method
crosstab = pd.crosstab(df["section"], df["study_method"], margins=True, margins_name="Total")
crosstab.to_csv(OUT / "section_by_study_method_crosstab.csv")

print(f"Section C / Online / score >= 80: {len(subset)} students")
print(stats.to_string(index=False))
print(by_section.to_string(index=False))
print(crosstab)
