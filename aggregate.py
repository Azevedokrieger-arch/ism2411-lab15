# ISM2411 Lab 15 - Aggregate & Chart
# Name: Joaquim Azevedo Krieger

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned sales data from Lab 14
df = pd.read_csv("data/clean_sales.csv")

# Convert order dates to datetime
df["order_date"] = pd.to_datetime(df["order_date"])


# -----Exercise 1 - Revenue by Region-----
# Which region generates the most revenue?

# Calculate total revenue by region
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()

# Sort from highest to lowest revenue
revenue_by_region = revenue_by_region.sort_values(
    "revenue", ascending=False
)

# Create a bar chart using Seaborn
# This also satisfies Exercise 5
plt.figure(figsize=(8, 5))

sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="steelblue"
)

# Add title and axis labels
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

# Save the chart
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Print the results
print("\nExercise 1 - Revenue by Region")
print(revenue_by_region)

# Finding: The South region generated the highest
# total revenue of $605,454.95.

# -----Exercise 2 - Monthly Revenue Trend-----
# Which month generates the most revenue?

# Extract the month from the order date
df["month"] = df["order_date"].dt.month

# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(
    range(1, 13), fill_value=0
)

# Create a line chart
plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="steelblue"
)

# Add title and axis labels
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

# Display all 12 months
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)

# Save the chart
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# Calculate peak month and average revenue
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

# Calculate percentage above average
percent_above = (
    (peak_revenue - average_revenue)
    / average_revenue
) * 100

# Print the results
print("\nExercise 2 - Monthly Revenue Trend")
print(monthly_revenue)
print(f"Peak month: {peak_month}")
print(f"Peak revenue: ${peak_revenue:,.2f}")
print(f"Average monthly revenue: ${average_revenue:,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

# Finding: December had the highest monthly revenue
# of $199,684.11, which was 26.48% above the average
# monthly revenue of $157,883.43.

# -----Exercise 3 - Order Size Distribution-----
# How are order values distributed?

# Create a histogram with 20 bins
plt.figure(figsize=(8, 5))

plt.hist(
    df["revenue"],
    bins=20,
    color="steelblue",
    edgecolor="black"
)

# Add title and axis labels
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")

# Save the chart
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

# Calculate mean and median order size
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

# Calculate skewness
skewness = df["revenue"].skew()

# Print the results
print("\nExercise 3 - Order Size Distribution")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")
print(f"Skewness: {skewness:.2f}")

# Finding: The mean order size is $409.32, while the
# median is $144.99. The distribution is right-skewed,
# so the median is a better measure of a typical order
# because it is less affected by unusually large orders.


# -----Exercise 4 - Custom Business Question-----
# Which region has the highest average order value?


# Calculate average order value by region
average_by_region = df.groupby("region")["revenue"].mean()

# Sort from highest to lowest
average_by_region = average_by_region.sort_values(
    ascending=False
)

# A bar chart is appropriate because it allows
# managers to compare average order values
# across different regions.

# Create a bar chart
plt.figure(figsize=(8, 5))

plt.bar(
    average_by_region.index,
    average_by_region.values,
    color="seagreen"
)

# Add title and axis labels
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")

# Save the chart
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Identify the region with the highest average
top_average_region = average_by_region.idxmax()
top_average_value = average_by_region.max()

# Print the results
print("\nExercise 4 - Average Order Value by Region")
print(average_by_region)
print(f"Top region: {top_average_region}")
print(f"Highest average order value: ${top_average_value:,.2f}")


# -----Exercise 5 - Seaborn Version-----

# The Matplotlib bar chart from Exercise 1 was
# replaced with a Seaborn bar chart using sns.barplot().

# Seaborn allows me to create a bar chart directly
# from a DataFrame by specifying the x and y columns,
# instead of passing two separate data sequences.



# -----Exercise 6 - Multiple Aggregations-----
# Which region has the most orders and the
# highest average order value?

# Calculate total revenue and order count
# for each region using agg()
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
).reset_index()

# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

# Identify the region with the most orders
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

# Identify the region with the highest average
highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

# Print the results
print("\nExercise 6 - Multiple Aggregations")
print(region_summary.to_string(index=False))

print(f"Region with most orders: {most_orders['region']}")
print(f"Number of orders: {most_orders['order_count']}")

print(f"Region with highest average: {highest_average['region']}")
print(f"Average order value: ${highest_average['average_order_value']:,.2f}")

# Finding: Add the actual results after running the code.


# -----Exercise 7 - Code Organization-----

# Each chart has a separate section with a heading,
# business question, explanatory comments, title,
# axis labels, and saved PNG file.

# -----Reflection - Self-Assessment----

# Question 1:
# Could someone understand the key findings of
# the charts after looking at them for 10 seconds?

# The charts have clear titles and axis labels that
# explain what each visualization represents.
# Adding value labels could make the exact revenue
# amounts easier to identify.


# Question 2:
# State the findings using numbers and context.

# Q1: The South region generated the highest total
# revenue of $605,454.95.

# Q2: December generated $199,684.11 in revenue,
# which was 26.48% above the monthly average.

# Q3: The average order size was $409.32, while
# the median was $144.99. The difference shows
# that unusually large orders increase the mean.


# Question 3:
# What felt difficult or unclear?

# One challenge was deciding how to organize the
# data before creating each chart. This lab helped
# me understand how to use groupby(), aggregation,
# and different chart types to answer business
# questions.

print("\nAll exercises completed.")
