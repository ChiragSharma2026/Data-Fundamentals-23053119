# ============================================================
# MINI PROJECT 4: E-Commerce Customer Purchase Analysis
# Python Analysis File
# Dataset: purchases.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# ── Create the dataset inline ────────────────────────────────
data = {
    'customer_id':   [1, 2, 3, 4, 5],
    'customer_name': ['Arjun', 'Sneha', 'Akash', 'Ritu', 'Meena'],
    'city':          ['Pune', 'Mumbai', 'Pune', 'Nagpur', 'Mumbai'],
    'product':       ['Mobile', 'Laptop', 'Headphones', 'Tablet', 'Mobile'],
    'quantity':      [1, 1, 2, 1, 2],
    'price':         [20000, 60000, 2000, 25000, 20000]
}

# ============================================================
# ORIGINAL TASKS (Given)
# ============================================================

# Python Task 1: Load dataset
# pd.DataFrame() builds the DataFrame; for CSV use pd.read_csv('purchases.csv')
df = pd.DataFrame(data)

print("=" * 50)
print("TASK 1: Dataset Loaded")
print("=" * 50)
print(df)

# ─────────────────────────────────────────────────────────────

# Python Task 2: Create column total_purchase
# Multiplies quantity × price element-wise and stores in a new column.
df['total_purchase'] = df['quantity'] * df['price']

print("\n" + "=" * 50)
print("TASK 2: Dataset with total_purchase Column")
print("=" * 50)
print(df[['customer_name', 'product', 'quantity', 'price', 'total_purchase']])

# ─────────────────────────────────────────────────────────────

# Python Task 3: Identify top customers
# Groups by customer, sums total_purchase, sorts highest first.
print("\n" + "=" * 50)
print("TASK 3: Top Customers by Total Spending")
print("=" * 50)
top_customers = df.groupby('customer_name')['total_purchase'].sum().sort_values(ascending=False).reset_index()
top_customers.columns = ['customer_name', 'total_spending']
print(top_customers)

# ─────────────────────────────────────────────────────────────

# Python Task 4: Analyze product popularity
# Groups by product, sums quantities, sorts highest first.
print("\n" + "=" * 50)
print("TASK 4: Product Popularity (by Total Quantity Sold)")
print("=" * 50)
product_popularity = df.groupby('product')['quantity'].sum().sort_values(ascending=False).reset_index()
product_popularity.columns = ['product', 'total_quantity_sold']
print(product_popularity)

# ============================================================
# ADDITIONAL TASKS (Added)
# ============================================================

# Python Task 5: Check dataset structure and statistics
# .info() shows column types; .describe() gives statistical summary.
print("\n" + "=" * 50)
print("TASK 5: Dataset Structure and Statistics")
print("=" * 50)
df.info()
print("\nStatistical Summary:")
print(df.describe().round(2))

# ─────────────────────────────────────────────────────────────

# Python Task 6: Calculate city-wise total revenue
# Groups by city and sums total_purchase to get revenue per city.
print("\n" + "=" * 50)
print("TASK 6: City-wise Total Revenue")
print("=" * 50)
city_revenue = df.groupby('city')['total_purchase'].sum().sort_values(ascending=False).reset_index()
city_revenue.columns = ['city', 'total_revenue']
print(city_revenue)

# ─────────────────────────────────────────────────────────────

# Python Task 7: Find the highest single purchase
# .idxmax() returns the index of the row with the maximum total_purchase.
print("\n" + "=" * 50)
print("TASK 7: Highest Single Purchase")
print("=" * 50)
max_purchase_idx = df['total_purchase'].idxmax()
print(df.loc[max_purchase_idx])

# ─────────────────────────────────────────────────────────────

# Python Task 8: Calculate product-level revenue summary
# Groups by product and aggregates both quantity and revenue.
print("\n" + "=" * 50)
print("TASK 8: Product Revenue Summary")
print("=" * 50)
product_revenue = df.groupby('product').agg(
    total_qty=('quantity', 'sum'),
    total_revenue=('total_purchase', 'sum'),
    avg_price=('price', 'mean')
).reset_index()
print(product_revenue.sort_values('total_revenue', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 9: Calculate percentage contribution of each city to revenue
# Divides each city's revenue by total revenue and multiplies by 100.
print("\n" + "=" * 50)
print("TASK 9: City Revenue Contribution (%)")
print("=" * 50)
total_rev = df['total_purchase'].sum()
city_revenue['pct'] = (city_revenue['total_revenue'] / total_rev * 100).round(2)
print(city_revenue)

# ─────────────────────────────────────────────────────────────

# Python Task 10: Detect any missing values in the dataset
# .isnull().sum() counts NaN entries per column.
print("\n" + "=" * 50)
print("TASK 10: Missing Values Check")
print("=" * 50)
print(df.isnull().sum())

# ─────────────────────────────────────────────────────────────

# Python Task 11: Filter customers from a specific city (Pune)
# Boolean indexing returns rows where city equals 'Pune'.
print("\n" + "=" * 50)
print("TASK 11: Customers from Pune")
print("=" * 50)
pune_customers = df[df['city'] == 'Pune']
print(pune_customers[['customer_name', 'product', 'total_purchase']])

# ─────────────────────────────────────────────────────────────

# Python Task 12: Rank customers by total spending
# .rank() with ascending=False gives rank 1 to the highest spender.
customer_ranks = top_customers.copy()
customer_ranks['rank'] = customer_ranks['total_spending'].rank(ascending=False, method='min').astype(int)
print("\n" + "=" * 50)
print("TASK 12: Customer Spending Ranks")
print("=" * 50)
print(customer_ranks.sort_values('rank'))

# ─────────────────────────────────────────────────────────────

# Python Task 13: Show overall total revenue
# .sum() adds all values in the total_purchase column.
print("\n" + "=" * 50)
print("TASK 13: Overall Total Revenue")
print("=" * 50)
print(f"Total Revenue: ₹{total_rev:,.0f}")

# ─────────────────────────────────────────────────────────────

# Python Task 14: Full customer purchase report
# Displays a clean final view of all key computed columns.
print("\n" + "=" * 50)
print("TASK 14: Complete Purchase Report")
print("=" * 50)
print(df[['customer_id', 'customer_name', 'city', 'product',
          'quantity', 'price', 'total_purchase']].to_string(index=False))

# ============================================================
# VISUALIZATION TASKS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Mini Project 4: E-Commerce Purchase Analysis', fontsize=14, fontweight='bold')

# Visualization 1: Bar chart → Product sales (total purchase value)
product_sales = df.groupby('product')['total_purchase'].sum()
axes[0].bar(product_sales.index, product_sales.values,
            color=['#4e79a7', '#f28e2b', '#e15759', '#76b7b2', '#59a14f'])
axes[0].set_title('Product Sales (Total Revenue)')
axes[0].set_xlabel('Product')
axes[0].set_ylabel('Total Revenue (₹)')
axes[0].tick_params(axis='x', rotation=15)
for i, v in enumerate(product_sales.values):
    axes[0].text(i, v + 500, f'₹{v:,.0f}', ha='center', fontsize=8)

# Visualization 2: Pie chart → City sales distribution
city_sales = df.groupby('city')['total_purchase'].sum()
axes[1].pie(city_sales.values, labels=city_sales.index, autopct='%1.1f%%',
            colors=['#4e79a7', '#f28e2b', '#e15759'], startangle=140)
axes[1].set_title('City Sales Distribution')

# Visualization 3: Bar chart → Customer spending comparison
cust_spend = df.groupby('customer_name')['total_purchase'].sum().sort_values(ascending=False)
axes[2].barh(cust_spend.index, cust_spend.values, color='#76b7b2')
axes[2].set_title('Customer Total Spending')
axes[2].set_xlabel('Total Spending (₹)')
axes[2].set_ylabel('Customer')
for i, v in enumerate(cust_spend.values):
    axes[2].text(v + 200, i, f'₹{v:,}', va='center', fontsize=8)

plt.tight_layout()
plt.savefig('MP4_Visualizations.png', dpi=150, bbox_inches='tight')
print("\nVisualizations saved as MP4_Visualizations.png")
