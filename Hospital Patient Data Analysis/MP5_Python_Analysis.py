# ============================================================
# MINI PROJECT 5: Hospital Patient Data Analysis
# Python Analysis File
# Dataset: patients.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# ── Create the dataset inline ────────────────────────────────
data = {
    'patient_id':     [1, 2, 3, 4, 5],
    'age':            [45, 30, 55, 22, 40],
    'gender':         ['Male', 'Female', 'Male', 'Female', 'Male'],
    'disease':        ['Diabetes', 'Fever', 'Heart Disease', 'Flu', 'Diabetes'],
    'doctor':         ['Dr Shah', 'Dr Patil', 'Dr Shah', 'Dr Kulkarni', 'Dr Shah'],
    'treatment_cost': [5000, 2000, 20000, 1500, 4500]
}

# ============================================================
# ORIGINAL TASKS (Given)
# ============================================================

# Python Task 1: Load dataset
# pd.DataFrame() constructs the DataFrame from the dict.
# For CSV file: df = pd.read_csv('patients.csv')
df = pd.DataFrame(data)

print("=" * 50)
print("TASK 1: Dataset Loaded")
print("=" * 50)
print(df)

# ─────────────────────────────────────────────────────────────

# Python Task 2: Calculate disease frequency
# value_counts() counts how many times each disease appears in the column.
print("\n" + "=" * 50)
print("TASK 2: Disease Frequency")
print("=" * 50)
disease_freq = df['disease'].value_counts().reset_index()
disease_freq.columns = ['disease', 'patient_count']
print(disease_freq)

# ─────────────────────────────────────────────────────────────

# Python Task 3: Calculate treatment cost statistics
# .describe() returns count, mean, std, min, quartiles, and max.
print("\n" + "=" * 50)
print("TASK 3: Treatment Cost Statistics")
print("=" * 50)
print(df['treatment_cost'].describe().round(2))
print(f"\nMean:   ₹{df['treatment_cost'].mean():,.2f}")
print(f"Median: ₹{df['treatment_cost'].median():,.2f}")
print(f"Min:    ₹{df['treatment_cost'].min():,}")
print(f"Max:    ₹{df['treatment_cost'].max():,}")

# ─────────────────────────────────────────────────────────────

# Python Task 4: Group patients by doctor
# groupby('doctor') partitions the DataFrame by doctor name.
print("\n" + "=" * 50)
print("TASK 4: Patients Grouped by Doctor")
print("=" * 50)
doctor_groups = df.groupby('doctor')
for doctor, group in doctor_groups:
    print(f"\nDoctor: {doctor} — {len(group)} patient(s)")
    print(group[['patient_id', 'age', 'disease', 'treatment_cost']].to_string(index=False))

# ============================================================
# ADDITIONAL TASKS (Added)
# ============================================================

# Python Task 5: Check dataset structure with .info() and .describe()
# .info() shows dtypes and non-null counts; .describe() shows stats.
print("\n" + "=" * 50)
print("TASK 5: Dataset Structure")
print("=" * 50)
df.info()
print("\nFull Statistical Summary:")
print(df.describe().round(2))

# ─────────────────────────────────────────────────────────────

# Python Task 6: Find the most common disease
# .idxmax() on value_counts gives the disease with highest frequency.
most_common_disease = df['disease'].value_counts().idxmax()
count = df['disease'].value_counts().max()
print("\n" + "=" * 50)
print("TASK 6: Most Common Disease")
print("=" * 50)
print(f"Most Common Disease: {most_common_disease} ({count} patients)")

# ─────────────────────────────────────────────────────────────

# Python Task 7: Find the doctor treating the most patients
# groupby on doctor, count patient_ids, find the max.
print("\n" + "=" * 50)
print("TASK 7: Doctor Treating Most Patients")
print("=" * 50)
doctor_workload = df.groupby('doctor')['patient_id'].count().sort_values(ascending=False)
print(doctor_workload.reset_index().rename(columns={'patient_id': 'total_patients'}))
print(f"\nBusiest Doctor: {doctor_workload.idxmax()} ({doctor_workload.max()} patients)")

# ─────────────────────────────────────────────────────────────

# Python Task 8: Calculate average treatment cost per disease
# Groups by disease column and computes mean treatment_cost per group.
print("\n" + "=" * 50)
print("TASK 8: Average Treatment Cost by Disease")
print("=" * 50)
avg_cost_disease = df.groupby('disease')['treatment_cost'].mean().round(2).sort_values(ascending=False).reset_index()
avg_cost_disease.columns = ['disease', 'avg_treatment_cost']
print(avg_cost_disease)

# ─────────────────────────────────────────────────────────────

# Python Task 9: Find the most expensive treatment
# .idxmax() returns the index of the row with maximum treatment_cost.
print("\n" + "=" * 50)
print("TASK 9: Most Expensive Treatment")
print("=" * 50)
expensive_idx = df['treatment_cost'].idxmax()
print(df.loc[expensive_idx])

# ─────────────────────────────────────────────────────────────

# Python Task 10: Classify treatment cost as Low / Medium / High
# apply() with a lambda function assigns a label based on cost threshold.
def cost_category(cost):
    if cost >= 10000:
        return 'High'
    elif cost >= 3000:
        return 'Medium'
    else:
        return 'Low'

df['cost_category'] = df['treatment_cost'].apply(cost_category)
print("\n" + "=" * 50)
print("TASK 10: Treatment Cost Categories")
print("=" * 50)
print(df[['patient_id', 'disease', 'treatment_cost', 'cost_category']])

# ─────────────────────────────────────────────────────────────

# Python Task 11: Count patients by gender
# value_counts() on the gender column gives count per gender.
print("\n" + "=" * 50)
print("TASK 11: Patient Count by Gender")
print("=" * 50)
print(df['gender'].value_counts())

# ─────────────────────────────────────────────────────────────

# Python Task 12: Find patients with treatment cost above average
# Filters rows where treatment_cost exceeds the column mean.
print("\n" + "=" * 50)
print("TASK 12: Patients with Above-Average Treatment Cost")
print("=" * 50)
mean_cost = df['treatment_cost'].mean()
above_avg = df[df['treatment_cost'] > mean_cost]
print(f"Average Cost: ₹{mean_cost:,.2f}")
print(above_avg[['patient_id', 'age', 'disease', 'doctor', 'treatment_cost']])

# ─────────────────────────────────────────────────────────────

# Python Task 13: Calculate total hospital revenue
# .sum() adds all treatment_cost values to give total income.
print("\n" + "=" * 50)
print("TASK 13: Total Hospital Revenue")
print("=" * 50)
total_revenue = df['treatment_cost'].sum()
print(f"Total Hospital Revenue: ₹{total_revenue:,}")

# ─────────────────────────────────────────────────────────────

# Python Task 14: Check for missing values
# .isnull().sum() counts NaN entries per column.
print("\n" + "=" * 50)
print("TASK 14: Missing Values Check")
print("=" * 50)
print(df.isnull().sum())

# ─────────────────────────────────────────────────────────────

# Python Task 15: Doctor workload summary (patients + total billing)
# Aggregates count of patients and sum of costs per doctor in one call.
print("\n" + "=" * 50)
print("TASK 15: Doctor Workload Summary")
print("=" * 50)
doctor_summary = df.groupby('doctor').agg(
    total_patients=('patient_id', 'count'),
    total_billing=('treatment_cost', 'sum'),
    avg_cost=('treatment_cost', 'mean')
).round(2).reset_index()
print(doctor_summary.sort_values('total_patients', ascending=False))

# ─────────────────────────────────────────────────────────────

# Python Task 16: Full patient summary report
# Displays all original and computed columns together cleanly.
print("\n" + "=" * 50)
print("TASK 16: Complete Patient Summary Report")
print("=" * 50)
print(df.to_string(index=False))

# ============================================================
# VISUALIZATION TASKS
# ============================================================

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Mini Project 5: Hospital Patient Data Analysis', fontsize=14, fontweight='bold')

# Visualization 1: Pie chart → Disease distribution
disease_counts = df['disease'].value_counts()
axes[0].pie(disease_counts.values, labels=disease_counts.index, autopct='%1.1f%%',
            colors=['#4e79a7', '#f28e2b', '#e15759', '#76b7b2'], startangle=140)
axes[0].set_title('Disease Distribution')

# Visualization 2: Bar chart → Doctor workload (patient count)
doc_patients = df.groupby('doctor')['patient_id'].count().sort_values(ascending=False)
axes[1].bar(doc_patients.index, doc_patients.values,
            color=['#4e79a7', '#f28e2b', '#e15759'])
axes[1].set_title('Doctor Workload (Patients Treated)')
axes[1].set_xlabel('Doctor')
axes[1].set_ylabel('Number of Patients')
for i, v in enumerate(doc_patients.values):
    axes[1].text(i, v + 0.05, str(v), ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('MP5_Visualizations.png', dpi=150, bbox_inches='tight')
print("\nVisualizations saved as MP5_Visualizations.png")
