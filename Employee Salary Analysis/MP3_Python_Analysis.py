# ============================================================
# MINI PROJECT 3: Employee Salary Analysis
# Python Analysis File
# Dataset: employees.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# ── Create the dataset inline ────────────────────────────────
data = {
    'emp_id':     [101, 102, 103, 104, 105],
    'name':       ['Anil', 'Sunita', 'Rohit', 'Neha', 'Ajay'],
    'department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'experience': [5, 7, 3, 8, 2],
    'salary':     [60000, 55000, 45000, 70000, 35000],
    'city':       ['Pune', 'Mumbai', 'Pune', 'Nagpur', 'Mumbai']
}

# ============================================================
# ORIGINAL TASKS (Given)
# ============================================================

# Python Task 1: Load dataset using Pandas
# pd.DataFrame() builds a DataFrame from the dictionary above.
# For CSV: df = pd.read_csv('employees.csv')
df = pd.DataFrame(data)

print("=" * 50)
print("TASK 1: Dataset Loaded")
print("=" * 50)
print(df)

# ─────────────────────────────────────────────────────────────

# Python Task 2: Calculate average salary
# .mean() computes the arithmetic mean across all rows in the salary column.
avg_salary = df['salary'].mean()
print("\n" + "=" * 50)
print("TASK 2: Average Salary")
print("=" * 50)
print(f"Average Salary: ₹{avg_salary:,.2f}")

# ─────────────────────────────────────────────────────────────

# Python Task 3: Identify the highest salary
# .max() returns the largest value in the salary column.
max_salary = df['salary'].max()
highest_paid_idx = df['salary'].idxmax()
highest_paid_name = df.loc[highest_paid_idx, 'name']
print("\n" + "=" * 50)
print("TASK 3: Highest Salary")
print("=" * 50)
print(f"Highest Salary: ₹{max_salary:,}")
print(f"Employee: {highest_paid_name}")

# ─────────────────────────────────────────────────────────────

# Python Task 4: Group salary by department
# groupby('department') partitions rows; .sum() totals salaries per group.
print("\n" + "=" * 50)
print("TASK 4: Total Salary by Department")
print("=" * 50)
dept_salary = df.groupby('department')['salary'].sum().reset_index()
dept_salary.columns = ['department', 'total_salary']
print(dept_salary.sort_values('total_salary', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 5: Analyze relationship between experience and salary
# .corr() computes Pearson correlation between two numerical Series.
print("\n" + "=" * 50)
print("TASK 5: Experience vs Salary Relationship")
print("=" * 50)
corr = df['experience'].corr(df['salary'])
print(f"Pearson Correlation (Experience vs Salary): {corr:.4f}")
print("Interpretation: " + (
    "Strong positive — more experience, higher salary."
    if corr > 0.7 else
    "Moderate positive relationship." if corr > 0.4 else
    "Weak relationship."
))

# ============================================================
# ADDITIONAL TASKS (Added)
# ============================================================

# Python Task 6: Check dataset structure with .info() and .describe()
# .info() shows dtypes and non-null counts; .describe() shows statistics.
print("\n" + "=" * 50)
print("TASK 6: Dataset Structure")
print("=" * 50)
df.info()
print("\nStatistical Summary:")
print(df.describe().round(2))

# ─────────────────────────────────────────────────────────────

# Python Task 7: Find employees earning above the average salary
# Computes the mean salary, then filters rows where salary exceeds it.
mean_sal = df['salary'].mean()
above_avg = df[df['salary'] > mean_sal]
print("\n" + "=" * 50)
print("TASK 7: Employees Earning Above Average Salary")
print("=" * 50)
print(f"Company Average Salary: ₹{mean_sal:,.2f}")
print(above_avg[['name', 'department', 'experience', 'salary']])

# ─────────────────────────────────────────────────────────────

# Python Task 8: Calculate average salary per department
# .agg('mean') computes the mean salary within each department group.
print("\n" + "=" * 50)
print("TASK 8: Average Salary by Department")
print("=" * 50)
dept_avg_sal = df.groupby('department')['salary'].mean().round(2).reset_index()
dept_avg_sal.columns = ['department', 'avg_salary']
print(dept_avg_sal.sort_values('avg_salary', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 9: Classify employees into salary bands
# apply() with lambda assigns a label based on each row's salary value.
def salary_band(sal):
    if sal >= 60000:
        return 'High'
    elif sal >= 45000:
        return 'Medium'
    else:
        return 'Low'

df['salary_band'] = df['salary'].apply(salary_band)
print("\n" + "=" * 50)
print("TASK 9: Employee Salary Bands")
print("=" * 50)
print(df[['name', 'department', 'salary', 'salary_band']])

# ─────────────────────────────────────────────────────────────

# Python Task 10: Sort employees by salary descending
# sort_values() reorders the DataFrame rows by the salary column.
print("\n" + "=" * 50)
print("TASK 10: Employees Sorted by Salary (Highest First)")
print("=" * 50)
sorted_df = df.sort_values('salary', ascending=False)
print(sorted_df[['name', 'department', 'experience', 'salary']].reset_index(drop=True))

# ─────────────────────────────────────────────────────────────

# Python Task 11: Find city-wise salary distribution
# Groups by city and computes total salary, average salary, and employee count.
print("\n" + "=" * 50)
print("TASK 11: City-wise Salary Distribution")
print("=" * 50)
city_sal = df.groupby('city').agg(
    total_salary=('salary', 'sum'),
    avg_salary=('salary', 'mean'),
    emp_count=('emp_id', 'count')
).round(2).reset_index()
print(city_sal)

# ─────────────────────────────────────────────────────────────

# Python Task 12: Check for missing values
# .isnull().sum() counts NaN values in each column.
print("\n" + "=" * 50)
print("TASK 12: Missing Values Check")
print("=" * 50)
print(df.isnull().sum())

# ─────────────────────────────────────────────────────────────

# Python Task 13: Calculate each employee's salary difference from company average
# Subtracts the mean salary from each row's salary and rounds the result.
df['diff_from_avg'] = (df['salary'] - df['salary'].mean()).round(2)
print("\n" + "=" * 50)
print("TASK 13: Salary Difference from Company Average")
print("=" * 50)
print(df[['name', 'department', 'salary', 'diff_from_avg']])

# ─────────────────────────────────────────────────────────────

# Python Task 14: Full employee summary report
# Displays all computed columns together in one clean table.
print("\n" + "=" * 50)
print("TASK 14: Complete Employee Summary Report")
print("=" * 50)
summary = df[['emp_id', 'name', 'department', 'experience', 'salary',
              'city', 'salary_band', 'diff_from_avg']]
print(summary.to_string(index=False))

# ============================================================
# VISUALIZATION TASKS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Mini Project 3: Employee Salary Analysis', fontsize=14, fontweight='bold')

# Visualization 1: Histogram → Salary distribution
axes[0].hist(df['salary'], bins=5, color='#4e79a7', edgecolor='white')
axes[0].set_title('Salary Distribution')
axes[0].set_xlabel('Salary (₹)')
axes[0].set_ylabel('Number of Employees')
axes[0].grid(True, alpha=0.3)

# Visualization 2: Bar chart → Department salary comparison
dept_sal_plot = df.groupby('department')['salary'].mean()
axes[1].bar(dept_sal_plot.index, dept_sal_plot.values, color=['#f28e2b', '#e15759', '#76b7b2'])
axes[1].set_title('Average Salary by Department')
axes[1].set_xlabel('Department')
axes[1].set_ylabel('Average Salary (₹)')
for i, v in enumerate(dept_sal_plot.values):
    axes[1].text(i, v + 500, f'₹{v:,.0f}', ha='center', fontsize=9)

# Visualization 3: Scatter plot → Experience vs Salary
axes[2].scatter(df['experience'], df['salary'], color='#e15759', s=100, zorder=5)
for _, row in df.iterrows():
    axes[2].annotate(row['name'], (row['experience'], row['salary']),
                     textcoords='offset points', xytext=(5, 5), fontsize=8)
axes[2].set_title('Experience vs Salary')
axes[2].set_xlabel('Experience (Years)')
axes[2].set_ylabel('Salary (₹)')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('MP3_Visualizations.png', dpi=150, bbox_inches='tight')
print("\nVisualizations saved as MP3_Visualizations.png")
