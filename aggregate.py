import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1

# Find the total revenue for each region.
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

# Create a bar chart to compare revenue across regions.
plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# The South had the highest revenue at $605,454.95,
# while the East had the lowest at $308,161.67.

# Exercise 2

# Find the total revenue for each month.
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum()

print(monthly_revenue)

# Create a line chart to show how revenue changes throughout the year.
plt.figure(figsize=(8, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# Find the month with the highest revenue and compare it to the average.
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percent_above = (peak_revenue - average_revenue) / average_revenue * 100

print("Peak month:", peak_month)
print("Percentage above average:", round(percent_above, 2))

# December had the highest revenue at $199,684.11,
# which was 26.48% higher than the monthly average.