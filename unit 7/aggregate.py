# exercise 1
import pandas as pd

df = pd.read_csv("data/clean_sales.csv")
print(df.head())
import matplotlib.pyplot as plt
revenue = df.groupby("region")["revenue"].sum().reset_index()
revenue = revenue.sort_values("revenue", ascending=False)

print(revenue)

plt.bar(revenue["region"], revenue["revenue"], color="blue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
# which region generates the most revenue?

# exercise 2
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print(monthly)
plt.figure()
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
#Which month had the highest revenue

# The peak month was November and it was 40.53% above average.

# exercise 3
plt.figure()
plt.hist(df["revenue"], bins=20)
plt.title("Order Size Distribution")
plt.xlim(0,8000)
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())
# Whats the usual amount of a customers order?

# The histogram is right skewed so we should use the median as a more accurate value of what the customers spend. 

# Which region has the most monthly revenue across the full year?
regional = df.groupby(["month", "region"])["revenue"].sum().unstack()

# exercise 4
regional.plot(kind="line", marker="o")
plt.title("Monthly Revenue by Region")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.legend(title="Region")
plt.savefig("charts/q4_regional_revenue.png")
plt.show()
# I want to use a line because this displays monthly revenue over the course of a year which is best interpreted through a line chart.

# exercise 5

import seaborn as sns
plt.figure()
sns.histplot(data=df, x="revenue", bins=20)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# the seaborn chart like has color thats easier to distinguish.

summary = df.groupby("region")["revenue"].agg(["sum", "count"])

summary["average_order_value"] = summary["sum"] / summary["count"]

print(summary)

# The west has the highest average order value with 521.010980.

#self assesment #1 No the order chart values need to be less so it would be easier to analyze the numbers for the order value per customer.
#Self assesment #2 The south region drove $670967.35 in revenue which is 12.92% over the average. Month 11's revenue was $247027.31 That is 40.53% over the average. 
# self assesment #3 I felt pretty confident outside of the syntax for calculating certain values. 