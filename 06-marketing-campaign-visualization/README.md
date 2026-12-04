# 06 · Marketing campaign visualisation

**Question:** Is higher advertising spend associated with more conversions?

**Data:** `data/marketing_data.csv`, 180 campaigns (Jan–Jun 2025) with CampaignID, Date, Channel, Total_Clicks, Total_Cost, Conversions

## Result
Spend and conversions are **strongly positively related (r = 0.71)**. Each extra $1,000 of spend is associated with about **35 more conversions**.
Efficiency varies sharply by channel: **Email** returns about **277 conversions per $1,000** of spend, versus about 47 for Search, which drives the most volume (8,147 conversions) at the highest cost.

![Ad spend vs conversions](outputs/scatter_cost_vs_conversions.png)

## Design choices
- One point per campaign (row-level, not aggregated by channel), so the relationship is visible
- Linear trend line with the effect size stated in business terms in the legend
- Currency-formatted x-axis, no gridlines, 3D or borders

## Executive narrative for the wider dashboard
| Visual | Title | Annotation |
|---|---|---|
| Spend vs conversions (scatter) | Higher ad spend drives more conversions, but Email delivers the most for the least | Points rise from left to right (r ≈ 0.7). Search sits in the high-cost / high-conversion area; Email reaches high conversions at low cost (~277 per $1,000). |
| Monthly trend (line) | Conversions nearly doubled by June | Monthly conversions rose from about 2,400 a month in Q1 to 4,787 in June, with small dips in February and May. |
| By channel (bar) | Search drives more conversions than any other channel | Search leads with 8,147 conversions: more than double Email (3,529) and about 44% of the total. |

## How to run
```bash
python scripts/scatter_cost_vs_conversions.py
```
