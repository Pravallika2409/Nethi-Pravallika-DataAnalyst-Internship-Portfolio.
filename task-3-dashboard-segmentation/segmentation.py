"""Task 3 - Customer segmentation (rule-based RFM-lite). Run: python segmentation.py"""
import pandas as pd

df = pd.read_csv("cleaned_sales_dataset.csv", parse_dates=["Order_Date"])
SNAPSHOT = pd.Timestamp("2026-01-01")          # day after last order in data

cust = df.groupby("Customer_ID").agg(
    orders=("Order_ID", "count"), revenue=("Total_Sales", "sum"),
    first=("Order_Date", "min"), last=("Order_Date", "max"),
    units=("Quantity", "sum"), age=("Age", "first"), city=("City", "last"),
    topcat=("Category", lambda s: s.mode().iat[0])).reset_index()

p75, p25 = cust.revenue.quantile(.75), cust.revenue.quantile(.25)

def segment(r):
    if r.orders >= 2:
        return "Champions" if r.revenue >= p75 else "Repeat Buyers"
    if r.revenue >= p75: return "High-Value One-Timers"
    if r.revenue >= p25: return "Mid-Value One-Timers"
    return "Low-Value One-Timers"

cust["Segment"] = cust.apply(segment, axis=1)
cust["Recency_Days"] = (SNAPSHOT - cust["last"]).dt.days
cust["Winback_Target"] = (cust.Segment == "High-Value One-Timers") & (cust.Recency_Days > 180)
cust.to_csv("customer_segments.csv", index=False)

summary = cust.groupby("Segment").agg(customers=("Customer_ID", "count"),
                                      revenue=("revenue", "sum"), avg_rev=("revenue", "mean"))
summary["rev_share_%"] = summary.revenue / summary.revenue.sum() * 100
print(summary.round(1))
