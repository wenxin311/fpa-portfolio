# 01 · Starbucks FY2027: What Has to Be True to Deliver the Promise?

**Day 1 of my 11-day FP&A portfolio** · Topic: the budget blueprint · Tool: Python (Google Colab)

## The problem
On Oct 29, 2026 Starbucks promised investors FY2027 non-GAAP EPS of **$3.15–3.25**, North America comps of about **+4%**, revenue down about **1%** and an operating margin of **13.5%–14.0%**. At the same time it is cutting support costs, closing underperforming coffeehouses, investing in coffeehouse labour, and moving China to a licensed joint venture.

**Which budget assumptions have to hold for the promise to be kept, which one is the most fragile, and where should resources go?**

## What I did
1. **Mapped the footprint.** An animated map of coffeehouses by market, FY2023–FY2026, split into company-operated and licensed (from the 10-K store tables).
2. **Built the budget by cost nature,** following the textbook: driver-based revenue and coffeehouse labour (semi-variable), incremental rent, zero-based G&A, and capex → D&A. The sub-budgets roll up to a master budget, with automated tie-out checks.
3. **Compared it with guidance and goal-sought the break-even assumptions,** then bridged FY2026 actual to the FY2027 budget.
4. **Ran scenarios.** A comps slider that moves EPS, plus a tornado chart that ranks the assumptions by how fragile they are.

## Findings (base case)
| | My budget | Guidance |
|---|---|---|
| Revenue growth | +0.3% | about −1% |
| Adjusted operating margin | 13.9% | 13.5%–14.0% |
| Adjusted EPS | $3.25 | $3.15–3.25 |

- **The most fragile assumption is cost-savings delivery, not comps.** If savings come in about a quarter short (≈$150M), EPS drops below guidance even with comps on plan.
- **Break-even comps are about +2.7%.** Each point of comps is worth about 7¢ of EPS.
- **Revenue is where I disagree with management.** Matching −1% requires North America closures to cost about twice the revenue I assumed.
- **Where to put resources:** invest in existing North American coffeehouses and capital-light licensed growth (China JV, Korea, Latin America, Turkey); pull back on new company-operated builds in North America and the U.K.

> **One sentence:** *[your conclusion]*

## Files
```
starbucks_fy2027_budget.ipynb     main notebook (Colab: Runtime → Run all; no uploads needed)
data/processed/                           10-K segment P&L and coffeehouse counts by market
outputs/coffeehouse_map.html      animated map (open in a browser)
outputs/budget_bridge.html        FY2026 → FY2027 bridge
outputs/eps_comp_slider.html      comps slider → EPS
outputs/eps_tornado.html          fragility ranking
outputs/master_budget_fy2027.csv
```

## Limitations
International uses H2 FY2026 × 2 with no seasonality adjustment. China H1 rent is estimated. The 40% fixed share of coffeehouse labour is a judgement call. EPS uses a 24% tax rate and 1,145M shares. The zero-based G&A is a public-data version.

## Sources
Starbucks Form 10-K for FY2026 (Notes 2, 10 and 17, MD&A, coffeehouse data); coffeehouse data in the FY2024 and FY2025 10-Ks; Q3 FY26 earnings release and call transcript (Jul 29, 2026); Q4 FY26 earnings release, SEC Form 8-K Exhibit 99.1 (Oct 29, 2026).

*Concepts follow the budget-blueprint unit of the FP&A textbook I'm working through. The textbook's own example is redone privately and is not published here.*
