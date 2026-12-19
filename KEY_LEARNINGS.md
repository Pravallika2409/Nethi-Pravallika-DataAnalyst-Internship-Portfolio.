# Key learnings and skills

*Draft written from the actual work. Edit it into your own voice before publishing.*

## What I built
A complete analytics workflow on one dataset: cleaning (Task 1), exploration with Python and SQL (Task 2), KPIs, segmentation and dashboard design (Task 3), and statistical validation with a business presentation (Task 4).

## Technical learnings
- **Data quality comes first.** Checking ID uniqueness, date ranges and calculated fields found a repeated `Order_ID` (ORD100050 nine times), five records dated 1 Jan 2026, and 13 unknown cities. Each affected how KPIs had to be calculated.
- **Counting rows vs distinct values matters.** In Power BI, `COUNTROWS` gives 1,000 orders; `DISTINCTCOUNT(Order_ID)` gives 992.
- **Match the method to the data.** Retention cohorts and funnels were impossible with 94.5% one-time buyers, so I used rule-based segmentation.
- **Statistics protects against false stories.** A visible gap in order value was not significant; city and gender differences were also noise.
- **Power and sample size.** With 52 repeat customers, only a gap of about 25% in order value is detectable.

## Professional learnings
- Correct your own earlier work when new evidence appears (see the Task 3 errata).
- Write for the audience: lead with the decision and recommended action.
- Document assumptions and limits openly; it builds trust.

## What I would do next
- Run a real A/B pilot (offer vs no offer) for high-value one-time customers and analyse it with a two-proportion test.
- Get a longer history and real product prices to enable cohort retention and price analysis.
- Add forecasting for monthly revenue.

## Skills summary
Python (pandas, SciPy, matplotlib, seaborn) · SQL · data cleaning · EDA · KPI design · customer segmentation · hypothesis testing · dashboard design (DAX, Power BI/Looker Studio) · presentation design · GitHub documentation
