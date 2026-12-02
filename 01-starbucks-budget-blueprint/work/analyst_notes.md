# Analyst Notes · 01 Starbucks FY2027 Budget

A running log of the questions I asked while building this project, and what I found. These feed the "Reading the map" section, the conclusion, and interview talking points.

---

## Q1. Why did Starbucks sell 60% of China retail? What does it gain?

**What happened (10-K Note 2, p.62):** On Mar 30, 2026 Boyu Capital bought 60% of Starbucks China retail at an enterprise value of about $4B. Starbucks received $3.1B and kept 40% (about $1.2B, equity method). It booked a $536.3M pre-tax gain, about $199.5M of tax on that gain, and $79.3M of deal costs in G&A. The 7,991 company-operated coffeehouses became licensed.

**Stated reasons (10-K MD&A):** local expertise to grow faster, enter more cities and compete better; shared aspiration of up to 20,000 China locations; proceeds used partly to reduce debt.

**Context:** China comps were negative in FY2024 and FY2025, with falling ticket. That pattern points to price competition from local chains.

| Gains | Costs |
|---|---|
| $3.1B cash, debt paydown | Lower revenue (main reason FY27 revenue guidance is −1%) |
| No capex needed to reach 20,000 stores | Less control over the customer experience and brand |
| Higher margin (royalties carry almost no cost) | Keeps only 40% of the upside |
| 40% stake keeps exposure to recovery | One-off tax and deal costs |
| Management can focus on North America | |

## Q2. What does Boyu get? (inference, not in the filings)

A world-famous brand with 8,000 operating stores; part of the purchase funded with JV debt, which amplifies returns; room to grow to 20,000; a belief that it can run the business better locally; and a later exit (sale or IPO). The deal works because the two sides see China's future differently.

## Q3. What data supports a decision like this? Why only China?

**Data needed:** compare two paths with discounted cash flows (NPV, covered on 12/4).

| A: keep operating | B: sell 60%, license, keep 40% |
|---|---|
| Comp trend, how long the price war lasts | Buyer's price (EV ≈ $4B) |
| Unit economics: sales, margin, payback per store | Royalty and product-sale income |
| Capex to reach 20,000 stores | 40% share of future JV profit |
| Return on that capital if spent in North America instead | One-off tax and deal costs |

**Why only China?** It wasn't the only one. Outside North America, Starbucks was already mostly licensed. At FY2026 year-end International had **20,936 licensed vs 2,495 company-operated** coffeehouses, and management says about 90% of International is now licensed (Q3 FY26 call). China was the big exception, and the deal brought it in line with the rest.

- Still company-operated: **Japan** (profitable, a key driver of International comps) and the **U.K.**, where Starbucks went the *other* way and bought back 113 licensed stores in FY2025.
- **North America** stays company-operated: it is the core market (about 76% of revenue), and the Back to Starbucks turnaround needs direct control of the coffeehouses.

**Takeaway:** neither model is better in general. Own the coffeehouses where you are the best operator and the market is core and profitable. License where local know-how and capital matter more, or where you can't win alone.

## Q4. What is "Back to Starbucks"? Is it done? Is it working?

- **When:** announced in Q4 FY2024 (10-K Note 18). In FY2026 management described the shift "from a strategy focused on business transformation into our plan for long-term growth" (10-K MD&A). It is **still in progress**, and FY2027 continues it (more uplifts, a technology "modernization year").
- **Goal:** win back customers and the "third place" with faster, more consistent service and warmer coffeehouses, aiming to be "the world's greatest customer service company."
- **What they are doing (Q3 FY26 call):**
  - *Green Apron Service* (launched Aug 2025): more labour hours, ownership for coffeehouse leaders, standards and coaching
  - *Coffeehouse uplifts*: low-cost refreshes; 1,000+ done in North America by Q3, target 1,500 by FY26 year-end, accelerating in FY27
  - Smart Queue, a simpler menu plus innovation, daily delivery, digital menu boards, a performance bonus of up to $300 per quarter for baristas
  - Closing underperforming coffeehouses (627 in FY25, 516 in FY26)
- **Where:** mainly **North America company-operated** coffeehouses. International licensees are being moved onto the same GROW performance system.
- **Results so far:**
  - NA comps **+6.6%** in FY26 (transactions +3.6%, ticket +3.0%; 10-K)
  - Two-thirds of NA coffeehouses at "four shots or more" in the GROW ranking, up 40+ points since launch
  - Food availability about 99% (+10 pts); target service times met across channels (Q3 call)
  - **Cost:** labour investment cut about 130bp from FY26 consolidated margin (10-K). Sales leverage more than offset it, and margin still rose 180bp.

**Where it shows up in my model:** NA comps (revenue), *Labour investment & wages* (coffeehouse costs), capex (uplifts → D&A), and the NA store-count effect (closures). In the tornado chart, comps and labour investment are two of the top four EPS drivers.

## Q5. The map hides change. How do I see who is growing?

Bubble size shows the *level* (thousands of stores), so changes of a few percent are invisible. Changes need their own chart. There are three ways to measure growth, and each answers a different question:

| Base | Formula | Question | Chart |
|---|---|---|---|
| Same market, prior year | (this year − last year) ÷ market's last year | Who is growing fastest? | Animated bar chart |
| All coffeehouses, same year | market ÷ total that year | Where is the weight, and how is it shifting? | Animated treemap |
| All coffeehouses, prior year | market's net change ÷ last year's total | Who drives total growth? (adds up to total growth) | Animated waterfall |

Findings: total coffeehouse growth slowed (+5.7% → +2.0% → +1.5%). Licensed international markets (Thailand, Philippines, Turkey, Korea, Latin America) grow 4–9% a year. U.S. company-operated went from +5.3% to negative, and Canada company-operated keeps shrinking. Watch for ownership transfers: China in FY26, the U.K. in FY25. They change the model, not the store count.

## Q6. Revenue, operating income or margin: which one to chart?

It depends on the story, but here all three tell **one** story: North America is the biggest and has the lowest margin. One chart shows all three at once: a variable-width bar where **width = revenue, height = margin, area = operating income**. North America is wide and flat (13.6%), International is narrow and taller (21.0%), Channel Development is a thin tower (46.8%).

## Q7. Since the weight is in North America, how do you raise its margin?

**What happened (margin bridge, FY25 → FY26, before restructuring):** NA margin went from 13.9% to 13.6% even with comps up 6.6%.
- Hurt: product & distribution +0.78 pts of revenue (coffee prices); coffeehouse opex +0.44 pts (Green Apron labour)
- Helped: G&A −0.47 pts (support-center cuts); D&A −0.24; other opex −0.24

**Levers for FY27, and where each sits in the budget:**
1. **Sales leverage:** comps grow faster than the fixed part of labour and rent → NA comps, labour fixed share
2. **Labour productivity:** keep the Green Apron investment from growing faster than sales → labour investment (bp)
3. **Coffee costs easing** → coffee cost (bp)
4. **Closing unprofitable coffeehouses:** removes their rent and labour → NA store-count effect, rent
5. **Support-center savings** → zero-based G&A, cost savings

This is the bridge from Step 2 (where the weight is) to Step 3 (budgeting the levers) and Step 5 (which lever is most fragile).

---

## Open questions to check on 12/2 (CFO fireside chat)
- Pace of uplifts and Green Apron labour cost in FY27
- How much of the $2B savings is still to come in FY27
- Closures planned for FY27 vs new builds
- China JV: royalty and equity income outlook
