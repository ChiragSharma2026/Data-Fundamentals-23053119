# ============================================================
# MINI PROJECT 2: Student Performance Analysis
# Python Analysis File
# Dataset: students.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# ── Create the dataset inline ────────────────────────────────
data = {
    'student_id':  [1, 2, 3, 4, 5],
    'name':        ['Amit', 'Riya', 'Karan', 'Pooja', 'Rahul'],
    'department':  ['CS', 'CS', 'IT', 'IT', 'CS'],
    'math':        [78, 88, 65, 92, 55],
    'science':     [85, 79, 70, 91, 60],
    'programming': [90, 85, 72, 95, 58],
    'attendance':  [92, 90, 80, 96, 70]
}

# ============================================================
# ORIGINAL TASKS (Given)
# ============================================================

# Python Task 1: Load dataset using Pandas
# pd.DataFrame() builds the DataFrame from the dictionary above.
# If reading from CSV: df = pd.read_csv('students.csv')
df = pd.DataFrame(data)

print("=" * 50)
print("TASK 1: Dataset Loaded")
print("=" * 50)
print(df)

# ─────────────────────────────────────────────────────────────

# Python Task 2: Create column average_marks
# Sums the three subject columns per row and divides by 3.
# .round(2) keeps the result to 2 decimal places.
df['average_marks'] = ((df['math'] + df['science'] + df['programming']) / 3).round(2)

print("\n" + "=" * 50)
print("TASK 2: Dataset with average_marks Column")
print("=" * 50)
print(df[['name', 'math', 'science', 'programming', 'average_marks']])

# ─────────────────────────────────────────────────────────────

# Python Task 3: Identify top-performing student
# .idxmax() returns the index of the row with the highest average_marks.
top_idx = df['average_marks'].idxmax()
top_student = df.loc[top_idx]
print("\n" + "=" * 50)
print("TASK 3: Top-Performing Student")
print("=" * 50)
print(f"Name: {top_student['name']}")
print(f"Department: {top_student['department']}")
print(f"Average Marks: {top_student['average_marks']}")

# ─────────────────────────────────────────────────────────────

# Python Task 4: Group data by department
# groupby('department') splits the DataFrame into groups for each department.
print("\n" + "=" * 50)
print("TASK 4: Students Grouped by Department")
print("=" * 50)
dept_groups = df.groupby('department')
for dept, group in dept_groups:
    print(f"\nDepartment: {dept}")
    print(group[['name', 'math', 'science', 'programming', 'average_marks']])

# ─────────────────────────────────────────────────────────────

# Python Task 5: Calculate average marks by department
# Aggregates multiple columns using mean within each department group.
print("\n" + "=" * 50)
print("TASK 5: Average Marks by Department")
print("=" * 50)
dept_avg = df.groupby('department')[['math', 'science', 'programming', 'average_marks']].mean().round(2)
print(dept_avg)

# ─────────────────────────────────────────────────────────────

# Python Task 6: Analyze relationship between attendance and marks
# Computes Pearson correlation between attendance and average_marks columns.
# Values close to 1 indicate strong positive correlation.
print("\n" + "=" * 50)
print("TASK 6: Attendance vs Marks Relationship")
print("=" * 50)
corr = df['attendance'].corr(df['average_marks'])
print(f"Pearson Correlation (Attendance vs Average Marks): {corr:.4f}")
print("Interpretation: " + (
    "Strong positive relationship — higher attendance linked to better marks."
    if corr > 0.7 else
    "Moderate positive relationship." if corr > 0.4 else
    "Weak or no clear linear relationship."
))

# ============================================================
# ADDITIONAL TASKS (Added)
# ============================================================

# Python Task 7: Check dataset structure with .info() and .describe()
# .info() shows column types and non-null counts.
# .describe() shows statistical summary for numeric columns.
print("\n" + "=" * 50)
print("TASK 7: Dataset Structure")
print("=" * 50)
df.info()
print("\nStatistical Summary:")
print(df.describe().round(2))

# ─────────────────────────────────────────────────────────────

# Python Task 8: Identify students with marks below 60 in any subject
# Boolean mask uses OR across all three subject columns.
print("\n" + "=" * 50)
print("TASK 8: Students Failing in Any Subject (below 60)")
print("=" * 50)
failing = df[(df['math'] < 60) | (df['science'] < 60) | (df['programming'] < 60)]
print(failing[['name', 'department', 'math', 'science', 'programming']])

# ─────────────────────────────────────────────────────────────

# Python Task 9: Add a Pass/Fail result column
# np-free approach using apply() with a lambda function.
# If any subject is below 60 the student is marked Fail.
df['result'] = df.apply(
    lambda row: 'Fail' if row['math'] < 60 or row['science'] < 60 or row['programming'] < 60 else 'Pass',
    axis=1
)
print("\n" + "=" * 50)
print("TASK 9: Pass/Fail Classification")
print("=" * 50)
print(df[['name', 'math', 'science', 'programming', 'result']])

# ─────────────────────────────────────────────────────────────

# Python Task 10: Count of Pass and Fail students
# value_counts() counts occurrences of each unique value in the result column.
print("\n" + "=" * 50)
print("TASK 10: Pass/Fail Count")
print("=" * 50)
print(df['result'].value_counts())

# ─────────────────────────────────────────────────────────────

# Python Task 11: Find highest scorer in each subject
# .idxmax() returns the index of the maximum value per column.
print("\n" + "=" * 50)
print("TASK 11: Highest Scorer per Subject")
print("=" * 50)
for subject in ['math', 'science', 'programming']:
    idx = df[subject].idxmax()
    print(f"{subject.capitalize()}: {df.loc[idx, 'name']} ({df.loc[idx, subject]})")

# ─────────────────────────────────────────────────────────────

# Python Task 12: Rank students by average_marks
# .rank() assigns a rank; method='min' gives lowest rank for ties.
# ascending=False means rank 1 = highest marks.
df['rank'] = df['average_marks'].rank(ascending=False, method='min').astype(int)
print("\n" + "=" * 50)
print("TASK 12: Student Rankings by Average Marks")
print("=" * 50)
print(df[['name', 'department', 'average_marks', 'rank']].sort_values('rank'))

# ─────────────────────────────────────────────────────────────

# Python Task 13: Find students with above-average attendance
# Computes the class attendance mean, then filters rows above it.
mean_attendance = df['attendance'].mean()
print("\n" + "=" * 50)
print("TASK 13: Students with Above-Average Attendance")
print("=" * 50)
print(f"Class Average Attendance: {mean_attendance:.2f}%")
above_avg_att = df[df['attendance'] > mean_attendance]
print(above_avg_att[['name', 'department', 'attendance']])

# ─────────────────────────────────────────────────────────────

# Python Task 14: Subject-wise class average
# Computes mean of each subject column directly.
print("\n" + "=" * 50)
print("TASK 14: Subject-wise Class Average")
print("=" * 50)
for subject in ['math', 'science', 'programming']:
    print(f"Average {subject.capitalize()}: {df[subject].mean():.2f}")

# ─────────────────────────────────────────────────────────────

# Python Task 15: Detect missing values
# .isnull().sum() counts NaN entries per column.
print("\n" + "=" * 50)
print("TASK 15: Missing Values Check")
print("=" * 50)
print(df.isnull().sum())

# ─────────────────────────────────────────────────────────────

# Python Task 16: Full student summary report
# Selects and displays a clean final summary of all key computed columns.
print("\n" + "=" * 50)
print("TASK 16: Complete Student Summary Report")
print("=" * 50)
summary = df[['student_id', 'name', 'department', 'math', 'science',
              'programming', 'average_marks', 'attendance', 'result', 'rank']]
print(summary.to_string(index=False))

# ============================================================
# VISUALIZATION TASKS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Mini Project 2: Student Performance Analysis', fontsize=14, fontweight='bold')

# Visualization 1: Bar chart → Student average marks
colors = ['#e15759' if r == 'Fail' else '#4e79a7' for r in df['result']]
axes[0].bar(df['name'], df['average_marks'], color=colors)
axes[0].set_title('Student Average Marks\n(Red = Fail)')
axes[0].set_xlabel('Student')
axes[0].set_ylabel('Average Marks')
axes[0].axhline(60, color='red', linestyle='--', alpha=0.5, label='Pass Line (60)')
axes[0].legend()
for i, v in enumerate(df['average_marks']):
    axes[0].text(i, v + 0.5, str(v), ha='center', fontsize=9)

# Visualization 2: Column chart → Department performance
dept_performance = df.groupby('department')['average_marks'].mean()
axes[1].bar(dept_performance.index, dept_performance.values, color=['#f28e2b', '#76b7b2'])
axes[1].set_title('Department Average Marks')
axes[1].set_xlabel('Department')
axes[1].set_ylabel('Average Marks')
for i, v in enumerate(dept_performance.values):
    axes[1].text(i, v + 0.3, f'{v:.2f}', ha='center', fontsize=10)

# Visualization 3: Scatter plot → Attendance vs Marks
axes[2].scatter(df['attendance'], df['average_marks'], color='#e15759', s=100, zorder=5)
for _, row in df.iterrows():
    axes[2].annotate(row['name'], (row['attendance'], row['average_marks']),
                     textcoords='offset points', xytext=(5, 5), fontsize=8)
axes[2].set_title('Attendance vs Average Marks')
axes[2].set_xlabel('Attendance (%)')
axes[2].set_ylabel('Average Marks')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('MP2_Visualizations.png', dpi=150, bbox_inches='tight')
print("\nVisualizations saved as MP2_Visualizations.png")
