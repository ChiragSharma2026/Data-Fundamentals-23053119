# ============================================================
# MINI PROJECT 1: Retail Store Sales Analysis
# Python Analysis File
# Dataset: sales_data.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# ── Create the dataset inline (same as CSV content) ──────────
data = {
    'order_id':   [1001, 1002, 1003, 1004, 1005],
    'order_date': ['2025-01-10', '2025-01-11', '2025-01-11', '2025-01-12', '2025-01-13'],
    'city':       ['Pune', 'Mumbai', 'Pune', 'Nagpur', 'Mumbai'],
    'product':    ['Laptop', 'Mobile', 'Headphones', 'Keyboard', 'Laptop'],
    'category':   ['Electronics', 'Electronics', 'Accessories', 'Accessories', 'Electronics'],
    'quantity':   [2, 3, 5, 4, 1],
    'price':      [50000, 20000, 2000, 1500, 50000]
}

# ============================================================
# ORIGINAL TASKS (Given)
# ============================================================

# Python Task 1: Load the dataset using Pandas
# pd.DataFrame() creates a DataFrame from the dict above.
# If using a CSV file, replace with: df = pd.read_csv('sales_data.csv')
df = pd.DataFrame(data)
df['order_date'] = pd.to_datetime(df['order_date'])
# pd.to_datetime converts the date strings to proper datetime objects.

print("=" * 50)
print("TASK 1: Dataset Loaded")
print("=" * 50)
print(df)

# ─────────────────────────────────────────────────────────────

# Python Task 2: Display first few rows of data
# .head() shows the first 5 rows by default.
print("\n" + "=" * 50)
print("TASK 2: First 5 Rows")
print("=" * 50)
print(df.head())

# ─────────────────────────────────────────────────────────────

# Python Task 3: Check dataset structure using .info() and .describe()
# .info() shows column names, data types, and non-null counts.
# .describe() shows statistical summary (mean, min, max, etc.).
print("\n" + "=" * 50)
print("TASK 3: Dataset Structure (.info)")
print("=" * 50)
df.info()

print("\n" + "=" * 50)
print("TASK 3: Statistical Summary (.describe)")
print("=" * 50)
print(df.describe())

# ─────────────────────────────────────────────────────────────

# Python Task 4: Create a new column total_sales
# Multiplies quantity and price element-wise and stores as a new column.
df['total_sales'] = df['quantity'] * df['price']
print("\n" + "=" * 50)
print("TASK 4: Dataset with total_sales Column")
print("=" * 50)
print(df[['order_id', 'product', 'quantity', 'price', 'total_sales']])

# ─────────────────────────────────────────────────────────────

# Python Task 5: Calculate total revenue
# .sum() adds up all values in the total_sales column.
total_revenue = df['total_sales'].sum()
print("\n" + "=" * 50)
print("TASK 5: Total Revenue")
print("=" * 50)
print(f"Total Revenue: ₹{total_revenue:,.0f}")

# ─────────────────────────────────────────────────────────────

# Python Task 6: Identify the most sold product
# Groups by product, sums quantities, finds the product with max quantity.
most_sold = df.groupby('product')['quantity'].sum().idxmax()
most_sold_qty = df.groupby('product')['quantity'].sum().max()
print("\n" + "=" * 50)
print("TASK 6: Most Sold Product")
print("=" * 50)
print(f"Most Sold Product: {most_sold} (Qty: {most_sold_qty})")

# ─────────────────────────────────────────────────────────────

# Python Task 7: Group sales by city
# groupby('city') groups rows by city, then sums total_sales for each group.
city_sales = df.groupby('city')['total_sales'].sum().reset_index()
city_sales.columns = ['city', 'city_revenue']
print("\n" + "=" * 50)
print("TASK 7: Sales Grouped by City")
print("=" * 50)
print(city_sales.sort_values('city_revenue', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 8: Calculate summary statistics
# Computes mean, median, std, min, max for key numeric columns.
print("\n" + "=" * 50)
print("TASK 8: Summary Statistics")
print("=" * 50)
stats = df[['quantity', 'price', 'total_sales']].agg(['mean', 'median', 'std', 'min', 'max'])
print(stats.round(2))

# ============================================================
# ADDITIONAL TASKS (Added)
# ============================================================

# Python Task 9: Calculate category-wise total revenue
# Groups by category column and sums total_sales to get revenue per category.
print("\n" + "=" * 50)
print("TASK 9: Category-wise Revenue")
print("=" * 50)
category_revenue = df.groupby('category')['total_sales'].sum().reset_index()
category_revenue.columns = ['category', 'revenue']
print(category_revenue.sort_values('revenue', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 10: Identify the highest-value single order
# .idxmax() returns the index of the row with the highest total_sales.
highest_order_idx = df['total_sales'].idxmax()
highest_order = df.loc[highest_order_idx]
print("\n" + "=" * 50)
print("TASK 10: Highest Value Order")
print("=" * 50)
print(highest_order)

# ─────────────────────────────────────────────────────────────

# Python Task 11: Filter orders from a specific city (Mumbai)
# Boolean indexing keeps only rows where city == 'Mumbai'.
print("\n" + "=" * 50)
print("TASK 11: Orders from Mumbai")
print("=" * 50)
mumbai_orders = df[df['city'] == 'Mumbai']
print(mumbai_orders)

# ─────────────────────────────────────────────────────────────

# Python Task 12: Find the average price per product
# Groups by product and calculates mean of the price column.
print("\n" + "=" * 50)
print("TASK 12: Average Price per Product")
print("=" * 50)
avg_price = df.groupby('product')['price'].mean().reset_index()
avg_price.columns = ['product', 'avg_price']
print(avg_price)

# ─────────────────────────────────────────────────────────────

# Python Task 13: Sort products by total revenue (descending)
# Groups by product, sums total_sales, sorts in descending order.
print("\n" + "=" * 50)
print("TASK 13: Products Ranked by Revenue")
print("=" * 50)
product_revenue = df.groupby('product')['total_sales'].sum().sort_values(ascending=False).reset_index()
product_revenue.columns = ['product', 'total_revenue']
print(product_revenue)

# ─────────────────────────────────────────────────────────────

# Python Task 14: Calculate percentage contribution of each product to total revenue
# Divides each product's revenue by total revenue and multiplies by 100.
print("\n" + "=" * 50)
print("TASK 14: Revenue Contribution % by Product")
print("=" * 50)
product_revenue['revenue_pct'] = (product_revenue['total_revenue'] / total_revenue * 100).round(2)
print(product_revenue)

# ─────────────────────────────────────────────────────────────

# Python Task 15: Detect any missing values in the dataset
# .isnull().sum() counts NaN values per column.
print("\n" + "=" * 50)
print("TASK 15: Missing Values Check")
print("=" * 50)
print(df.isnull().sum())
print("No missing values found." if df.isnull().sum().sum() == 0 else "Missing values detected!")

# ─────────────────────────────────────────────────────────────

# Python Task 16: Display orders with total_sales above the mean total_sales
# Filters rows where total_sales is above the column mean.
print("\n" + "=" * 50)
print("TASK 16: Orders Above Average Total Sales")
print("=" * 50)
mean_sales = df['total_sales'].mean()
above_avg = df[df['total_sales'] > mean_sales]
print(f"Mean total_sales: ₹{mean_sales:,.0f}")
print(above_avg[['order_id', 'product', 'city', 'total_sales']])

# ─────────────────────────────────────────────────────────────

# Python Task 17: Monthly sales trend analysis
# Extracts month from order_date and groups total_sales by month.
print("\n" + "=" * 50)
print("TASK 17: Monthly Sales Trend")
print("=" * 50)
df['month'] = df['order_date'].dt.to_period('M')
monthly_sales = df.groupby('month')['total_sales'].sum().reset_index()
monthly_sales.columns = ['month', 'monthly_revenue']
print(monthly_sales)

# ─────────────────────────────────────────────────────────────

# Python Task 18: Find top 3 orders by total_sales value
# Sorts by total_sales in descending order and takes first 3 rows.
print("\n" + "=" * 50)
print("TASK 18: Top 3 Orders by Value")
print("=" * 50)
top3 = df.nlargest(3, 'total_sales')[['order_id', 'product', 'city', 'total_sales']]
print(top3)

# ─────────────────────────────────────────────────────────────

# Python Task 19: Create a product-level summary table
# Merges multiple aggregations into one clean summary DataFrame.
print("\n" + "=" * 50)
print("TASK 19: Product-Level Summary Table")
print("=" * 50)
summary = df.groupby('product').agg(
    total_qty=('quantity', 'sum'),
    avg_price=('price', 'mean'),
    total_revenue=('total_sales', 'sum'),
    num_orders=('order_id', 'count')
).reset_index()
print(summary)

# ============================================================
# VISUALIZATION TASKS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Mini Project 1: Retail Store Sales Analysis', fontsize=14, fontweight='bold')

# Visualization Task 1: Bar chart → Product vs Total Sales
prod_sales = df.groupby('product')['total_sales'].sum()
axes[0].bar(prod_sales.index, prod_sales.values, color=['#4e79a7', '#f28e2b', '#e15759', '#76b7b2'])
axes[0].set_title('Product vs Total Sales')
axes[0].set_xlabel('Product')
axes[0].set_ylabel('Total Sales (₹)')
axes[0].tick_params(axis='x', rotation=15)
for i, v in enumerate(prod_sales.values):
    axes[0].text(i, v + 1000, f'₹{v:,.0f}', ha='center', fontsize=8)

# Visualization Task 2: Pie chart → Category sales distribution
cat_sales = df.groupby('category')['total_sales'].sum()
axes[1].pie(cat_sales.values, labels=cat_sales.index, autopct='%1.1f%%',
            colors=['#4e79a7', '#f28e2b'], startangle=140)
axes[1].set_title('Category Sales Distribution')

# Visualization Task 3: Line chart → Sales by date
date_sales = df.groupby('order_date')['total_sales'].sum()
axes[2].plot(date_sales.index, date_sales.values, marker='o', color='#e15759', linewidth=2)
axes[2].set_title('Sales by Date')
axes[2].set_xlabel('Order Date')
axes[2].set_ylabel('Total Sales (₹)')
axes[2].tick_params(axis='x', rotation=20)
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('MP1_Visualizations.png', dpi=150, bbox_inches='tight')
print("\nVisualizations saved as MP1_Visualizations.png")
