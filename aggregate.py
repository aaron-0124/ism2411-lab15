# Self-Assessment Questions:
# 1) Yes, I think someone who hasn't seen the dataset before
# would understand my charts because each chart has a title
# and labels that clearly explain what is being compared.


# 2) The South had the highest revenue at $605,454.95,
# while the East had the lowest at $308,161.67.

# December had the highest monthly revenue at $199,684.11,
# which was 26.48% higher than the monthly average.

# The median order size was $144.99, while the average was
# $409.32. I think the median better represents a normal
# order size because larger orders bring the average up.


# 3) The hardest part of this lab was working with Seaborn
# because I had more experience using Matplotlib. One thing
# I learned was how different types of charts can help answer
# different business questions. Looking at charts also made
# it easier for me to understand the results without having
# to go through all the numbers individually.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# ----------------------------------------
# Exercise 1 - Revenue by Region
# Which region brings in the most revenue?
# ----------------------------------------

# Find the total revenue for each region.
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

# Create a bar chart to compare revenue across regions.
plt.figure(figsize=(8, 5))
# Exercise 5 Seaborn version
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# The South had the highest revenue at $605,454.95,
# while the East had the lowest at $308,161.67.

# I noticed that Seaborn makes the bars a slightly lighter
# shade of blue, but the data shown is still the same.

# ----------------------------------------
# Exercise 2 - Monthly Revenue Trend
# Which month has the highest revenue?
# ----------------------------------------

# Find the total revenue for each month.
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum()

print(monthly_revenue)

# Create a line chart to show how revenue changes throughout the year.
plt.figure(figsize=(8, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="yellow")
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

# ----------------------------------------
# Exercise 3 - Order Size Distribution
# How are order sizes spread out?
# ----------------------------------------

# Create a histogram to show how order sizes are spread out.
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="red", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Size ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

# Find the average and median order size.
print("Mean order size:", round(df["revenue"].mean(), 2))
print("Median order size:", round(df["revenue"].median(), 2))

# The data is skewed to the right since the average order size
# is $409.32 and the median is only $144.99. This shows that
# some larger orders are causing the average to be much higher.

# ----------------------------------------
# Exercise 4 - Units Sold by Category
# Which product category sells the most units?
# ----------------------------------------

# Which product category sells the most?

category_sales = df.groupby("product_category")["quantity_sold"].sum().reset_index()
category_sales = category_sales.sort_values("quantity_sold", ascending=False)

print(category_sales)

# I chose a bar chart because it makes it easier to see
# which product category sold the most units.
plt.figure(figsize=(8, 5))
plt.bar(category_sales["product_category"], category_sales["quantity_sold"], color="green")
plt.title("Total Units Sold by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Paper sold the most at 8,516 unites, while Appliances
# sold the least at 752 units.

# Exercise 6

# Find the total revenue and number of orders for each region.
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

# Find the average amount spent per order in each region.
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
).round(2)

print(region_summary)

# The South had the most orders at 1,465, but the North
# had the highest average order value at $454.00.

