# Data Analyst Portfolio: SQL, Python & Data Visualization

End-to-end analyst work on realistic business datasets: extracting data with SQL, cleaning and joining messy sources, validating data quality, exploring distributions and relationships, and building charts that answer business questions for stakeholders.

Built while completing the Coursera **Data Analyst: SQL, Analysis, and Visualization** specialization. All write-ups, code and charts are my own.

**Tools:** SQL (MySQL / SQLite / SQL Server), Python (pandas, NumPy, Matplotlib)

---

## Projects

| # | Project | Business question | Skills | Key result |
|---|---------|-------------------|--------|------------|
| 01 | [E-commerce SQL analysis](01-sql-ecommerce-analysis/) | Who are our high-value customers? How do we fix miscategorised products safely? | `JOIN`, `GROUP BY` / `HAVING`, `UPDATE` in a transaction | 445 customers spent more than $500; 160 desk products recategorised without touching other rows |
| 02 | [Data cleaning, joins & feature engineering](02-data-cleaning-joins-feature-engineering/) | Can we build one analysis-ready table from three sources? | Left joins, key standardisation, date math, safe division, categorical grouping | 150-row master table with no lost sales; 8 orphan products and 23 unshipped orders flagged |
| 03 | [Data quality validation](03-data-quality-validation/) | Can this sales data be trusted for an executive dashboard? | Duplicate detection, median imputation, profiling | 9 duplicate records removed; all missing profit values filled |
| 04 | [Student performance analysis](04-student-performance-analysis/) | How do study habits relate to exam scores? | Filtering, descriptive statistics, grouped summaries, cross-tabs, correlation | Study hours and scores are strongly correlated (r = 0.80) |
| 05 | [Subscription target tracking](05-subscription-target-tracking/) | Which regions meet the 60% Premium subscriber target? | Grouped percentages, target-line bar chart, insight-first titles | East (72.8%) and North (63.9%) beat the target; West and South fall short |
| 06 | [Marketing campaign visualisation](06-marketing-campaign-visualization/) | Does higher ad spend drive more conversions? | Scatter plot design, trend line, executive narrative | ~35 more conversions per extra $1,000 (r = 0.71); Email is the most cost-efficient channel |

---

## Selected visuals

| Subscription target tracking | Marketing spend vs conversions |
|---|---|
| ![Premium % by region vs target](05-subscription-target-tracking/outputs/premium_pct_by_region_vs_target.png) | ![Ad spend vs conversions](06-marketing-campaign-visualization/outputs/scatter_cost_vs_conversions.png) |

---

## Repository structure

```
.
├── 01-sql-ecommerce-analysis/
│   ├── data/          # customers, orders, products
│   └── sql/           # high_value_customers.sql, update_product_category.sql
├── 02-data-cleaning-joins-feature-engineering/
│   ├── data/          # sales, product, shipping, customer transaction sources
│   ├── scripts/       # build_master_dataset.py, engineer_features.py
│   └── outputs/       # master_dataset.csv, customer_transactions_engineered.csv
├── 03-data-quality-validation/      # data/ · scripts/ · outputs/
├── 04-student-performance-analysis/ # data/ · scripts/ · outputs/{tables,figures}/
├── 05-subscription-target-tracking/ # data/ · scripts/ · outputs/
├── 06-marketing-campaign-visualization/
├── requirements.txt
└── README.md
```

Each project folder has its own `README.md` with the question, approach and results.

---

## How to run

```bash
git clone https://github.com/<your-username>/data-analyst-portfolio-sql-python.git
cd data-analyst-portfolio-sql-python
pip install -r requirements.txt

# Each script reads from its project's data/ folder and writes to outputs/,
# so it can be run from any working directory, e.g.:
python 02-data-cleaning-joins-feature-engineering/scripts/build_master_dataset.py
```

The SQL files in `01-sql-ecommerce-analysis/sql/` run in MySQL Workbench or DB Browser for SQLite after importing the CSVs in `data/`.

---

## Approach and principles

- **Check before trusting:** every dataset is profiled for missing values, duplicates and inconsistent formats before analysis.
- **Keep every valid record:** left joins and targeted fixes, so cleaning never silently drops business data.
- **Make choices explicit:** edge cases (zero item counts, unmatched keys, ties) are handled in code and documented.
- **Lead with the takeaway:** chart titles state the finding, not just the topic.

---

## Data

The datasets are synthetic practice data provided as part of the course and are used here for learning and demonstration only.

## Author

**Chan Ching Lam (Karen)** · MRes Cognitive Neuroscience, UCL
