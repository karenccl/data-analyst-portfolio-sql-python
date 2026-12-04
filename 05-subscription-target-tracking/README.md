# 05 · Subscription target tracking

**Question:** Which regions meet the 60% Premium-subscriber target?

**Data:** `data/user_demographics.csv`, 950 users with user_id, region, subscription_tier (Premium / Free)

## Result
| Region | Premium / total | Premium % | vs 60% target |
|---|---|---|---|
| East | 182 / 250 | 72.8% | above |
| North | 179 / 280 | 63.9% | above |
| West | 114 / 200 | 57.0% | 3 pts short |
| South | 103 / 220 | 46.8% | 13 pts short |

![Premium % by region vs target](outputs/premium_pct_by_region_vs_target.png)

## Design choices
- Bar chart with a dashed 60% reference line: the right chart for comparing categories against a threshold
- Insight-first title that states the finding, not just the topic
- Colour used only to encode above / below target; bars sorted high to low
- Value and count labels placed so they never collide with the target line

## How to run
```bash
python scripts/premium_vs_target.py
```
