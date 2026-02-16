# Chipotle Financial Analysis Dashboard — Feature Guide

**FBLA Financial Statement Analysis 2025-2026**
Jonathan Parran & Matthew Georgiadi

---

## How to Run It

**Option A — Cloud (easiest):**
Open the Streamlit Cloud link in any browser. Nothing to install.

**Option B — Local:**
1. Install Python 3.12 from python.org
2. Open a terminal in the project folder
3. Run: `pip install -r requirements.txt`
4. Run: `streamlit run app.py`
5. Opens at http://localhost:8501

---

## Tab Breakdown

### Tab 1: Overview

The landing page. Shows the big picture at a glance.

**Top row of cards:**
- Revenue ($11.3B, +14.6% YoY)
- Net Income ($1.53B, +24.9% YoY)
- Operating Margin (16.7%, +90 bps YoY)
- Free Cash Flow ($1.49B, +25.3% YoY)

**Second row of cards:**
- Restaurant count (3,726, +304 net new)
- Long-term Debt ($0 — zero debt)
- ROE (42%, vs 20% industry average)
- Current Ratio (1.34x, vs 0.78x industry)

**Charts:**
- Revenue & Net Income trend (2021-2024) — bar chart with line overlay
- Restaurant count growth (2021-2024)

This tab answers the rubric's "What changed?" at a high level.

---

### Tab 2: Financial Statements

Toggle between four views using the radio buttons at the top:

**Income Statement:**
- Table with Revenue, Cost of Sales, Labor, SG&A, Operating Income, Net Income, EPS for all 4 years
- Line chart showing cost structure as % of revenue (food costs, labor, SG&A trends)
- Key thing to point out: net income grew faster than revenue = operating leverage

**Balance Sheet:**
- Table with Cash, Investments, Inventory, PP&E, Total Assets, Current Liabilities, Debt, Equity
- Grouped bar chart: Assets vs Liabilities vs Equity side by side
- Key thing to point out: $0 long-term debt, current ratio 1.34x

**Cash Flow:**
- Table with Operating, Investing, Financing cash flows + CapEx + Buybacks
- Grouped bar chart of all three cash flow categories
- Separate Free Cash Flow bar chart (Operating - CapEx)
- Key thing to point out: $1.49B FCF funds growth without borrowing

**Stockholders' Equity:**
- Component breakdown table (common stock, APIC, retained earnings, treasury stock)
- Trend chart showing retained earnings, total equity, and treasury stock over time
- Key thing to point out: $0 dividends, $996M in buybacks, growth-focused strategy

This tab covers every line item the rubric requires.

---

### Tab 3: Ratio Analysis

All the ratios judges care about, organized into four categories:

**Profitability:**
- Operating Margin: 16.7% (industry 8%)
- Net Profit Margin: 13.6% (industry 7.5%)
- ROE: 42% (industry 20%)
- Includes margin trend chart (2021-2024)

**Liquidity:**
- Current Ratio: 1.34x (industry 0.78x)
- Cash Ratio: 0.56x (industry 0.20x)

**Efficiency:**
- Asset Turnover: 1.23x (industry 1.0x)
- Inventory Turnover: 66.6x (industry 40x)
- ROA: 17.8% (industry 8-12%)

**Solvency:**
- Debt-to-Equity: 0.00 (industry 0.50)
- Interest Coverage: N/A (no debt)

**Competitive Benchmarking Table:**
Side-by-side comparison of Chipotle vs McDonald's vs Starbucks vs CAVA across key metrics. This is what makes our analysis stand out — we don't just report numbers, we contextualize them.

This tab answers "What does it mean?" from the rubric.

---

### Tab 4: DCF Valuation

This is the Discounted Cash Flow model — it projects Chipotle's future cash flows and calculates what the company is worth today.

**Interactive sliders:**
- WACC (weighted avg cost of capital): default 9.5%
- Terminal Growth Rate: default 3%
- Operating Margin: default 16.7%
- Year 1 Revenue Growth: default 12% (tapers down over 5 years)

**What it shows:**
- 5-year projection table (2025-2029): Revenue, Growth %, EBIT, NOPAT, FCF, and present value of each year's FCF
- Valuation summary cards: PV of FCFs, PV of Terminal Value, Enterprise Value, Implied Price/Share
- Projected revenue chart (actual 2021-2024 + projected 2025-2029)
- Sensitivity table: shows how the price/share changes across different WACC and terminal growth rate combinations

**Why this matters for competition:**
Most teams just report historical ratios. We built a forward-looking valuation model. If a judge asks "what do you think the stock is worth?", we have an answer backed by math.

---

### Tab 5: Scenario Analysis

This is where our Three A's strategic recommendations come to life with real numbers.

**Automate slider:**
- Adjust margin improvement in basis points (default 75 bps)
- Models the impact of deploying Hyphen/Autocado automation across stores
- Our estimate: 50-100 bps of labor cost savings

**Accelerate inputs:**
- 5 input boxes, one per year (2025-2029)
- Enter additional revenue ($M) from international expansion
- Default ramps from $10M in 2025 to $150M in 2029
- Models Mexico (Alsea), Middle East, Canada growth

**Arbitrage sliders:**
- Tariff COGS headwind (default 60 bps — from Chipotle's own 10-K estimate)
- % of risk mitigated by supply chain diversification (default 50%)
- Shows net tariff impact after mitigation

**Combined result:**
- Side-by-side: Base Case price vs Scenario price with dollar and % change
- FCF comparison chart: base case vs Three A's scenario
- Waterfall chart: shows exactly how much value each A contributes (Automate adds $X, Accelerate adds $Y, Arbitrage saves $Z)

**Why this matters for competition:**
The rubric's "Exceeds Expectations" for strategic recommendations says: "Each idea is strongly supported by financial data." This tab literally quantifies each recommendation's dollar impact. No other team will have this.

---

## Quick Tips for Presenting

1. Start on the Overview tab for your opening — it's your hook
2. Flip to Financial Statements as you walk through "What Changed?"
3. Jump to Ratio Analysis for "What Does It Mean?"
4. For "What's Next?", use Scenario Analysis to show the Three A's with live numbers
5. Keep DCF Valuation as a Q&A backup — if a judge asks about valuation, pull it up
6. The sliders are interactive — you can adjust assumptions live if a judge challenges a number

---

## File Structure

```
chipotle-financial-model/
  app.py            — Main dashboard (Streamlit app)
  data.py           — All financial data (hardcoded from 10-K filings)
  dcf.py            — DCF valuation model logic
  requirements.txt  — Python package dependencies
```

All data comes from Chipotle's 10-K FY2024 filed with SEC EDGAR. No external API calls. Works offline.
