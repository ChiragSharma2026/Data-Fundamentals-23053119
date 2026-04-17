-- ============================================================
-- MINI PROJECT 5: Hospital Patient Data Analysis
-- SQL Queries File
-- Dataset: patients.csv
-- ============================================================

-- TABLE SETUP
CREATE TABLE IF NOT EXISTS patients (
    patient_id     INT PRIMARY KEY,
    age            INT,
    gender         VARCHAR(10),
    disease        VARCHAR(50),
    doctor         VARCHAR(50),
    treatment_cost DECIMAL(10,2)
);

INSERT INTO patients VALUES
(1, 45, 'Male',   'Diabetes',     'Dr Shah',     5000),
(2, 30, 'Female', 'Fever',        'Dr Patil',    2000),
(3, 55, 'Male',   'Heart Disease','Dr Shah',    20000),
(4, 22, 'Female', 'Flu',          'Dr Kulkarni', 1500),
(5, 40, 'Male',   'Diabetes',     'Dr Shah',     4500);

-- ============================================================
-- ORIGINAL TASKS (Given)
-- ============================================================

-- SQL Task 1: Display all patient records
-- Fetches every row and column from the patients table.
SELECT * FROM patients;

-- SQL Task 2: Count patients by disease
-- Groups by disease and counts how many patients have each condition.
SELECT disease, COUNT(*) AS patient_count
FROM patients
GROUP BY disease
ORDER BY patient_count DESC;

-- SQL Task 3: Calculate average treatment cost
-- AVG() computes the mean treatment cost across all patients.
SELECT ROUND(AVG(treatment_cost), 2) AS avg_treatment_cost
FROM patients;

-- SQL Task 4: Identify the doctor treating the most patients
-- Groups by doctor, counts patients, returns doctor with the highest count.
SELECT doctor, COUNT(*) AS total_patients
FROM patients
GROUP BY doctor
ORDER BY total_patients DESC
LIMIT 1;

-- ============================================================
-- ADDITIONAL TASKS (Added)
-- ============================================================

-- SQL Task 5: Find the minimum and maximum treatment cost
-- MIN and MAX return the cheapest and most expensive treatments respectively.
SELECT MIN(treatment_cost) AS min_cost,
       MAX(treatment_cost) AS max_cost
FROM patients;

-- SQL Task 6: Calculate total treatment cost per doctor
-- Groups by doctor and sums treatment_cost to show each doctor's total billing.
SELECT doctor, SUM(treatment_cost) AS total_billing
FROM patients
GROUP BY doctor
ORDER BY total_billing DESC;

-- SQL Task 7: Count patients by gender
-- Groups by gender column and counts rows in each group.
SELECT gender, COUNT(*) AS patient_count
FROM patients
GROUP BY gender;

-- SQL Task 8: Find all patients treated by a specific doctor (Dr Shah)
-- WHERE clause filters rows where the doctor column matches the given name.
SELECT patient_id, age, gender, disease, treatment_cost
FROM patients
WHERE doctor = 'Dr Shah';

-- SQL Task 9: Find the most expensive treatment case
-- Orders by treatment_cost descending and shows only the top row.
SELECT patient_id, age, disease, doctor, treatment_cost
FROM patients
ORDER BY treatment_cost DESC
LIMIT 1;

-- SQL Task 10: Calculate average treatment cost per disease
-- Groups by disease and averages treatment_cost within each group.
SELECT disease, ROUND(AVG(treatment_cost), 2) AS avg_cost
FROM patients
GROUP BY disease
ORDER BY avg_cost DESC;

-- SQL Task 11: Calculate average age of patients per disease
-- Groups by disease and computes the mean age for each group.
SELECT disease, ROUND(AVG(age), 1) AS average_age
FROM patients
GROUP BY disease;

-- SQL Task 12: List patients with treatment cost above average
-- Subquery computes the overall average; outer query filters rows above it.
SELECT patient_id, age, disease, doctor, treatment_cost
FROM patients
WHERE treatment_cost > (SELECT AVG(treatment_cost) FROM patients);

-- SQL Task 13: Find how many unique diseases exist in the dataset
-- COUNT(DISTINCT disease) counts unique values in the disease column.
SELECT COUNT(DISTINCT disease) AS unique_diseases
FROM patients;

-- SQL Task 14: Classify treatment cost as Low, Medium, or High
-- CASE assigns a label based on the treatment_cost range.
SELECT patient_id, disease, treatment_cost,
       CASE
           WHEN treatment_cost >= 10000 THEN 'High'
           WHEN treatment_cost >= 3000  THEN 'Medium'
           ELSE 'Low'
       END AS cost_category
FROM patients;

-- SQL Task 15: Rank diseases by total treatment cost
-- Sums cost per disease, then uses RANK() to assign revenue rank.
SELECT disease,
       SUM(treatment_cost) AS total_cost,
       RANK() OVER (ORDER BY SUM(treatment_cost) DESC) AS cost_rank
FROM patients
GROUP BY disease;

-- SQL Task 16: Show doctor workload with total patients and total billing
-- Combines COUNT and SUM in one GROUP BY for a full doctor summary.
SELECT doctor,
       COUNT(*) AS total_patients,
       SUM(treatment_cost) AS total_billing,
       ROUND(AVG(treatment_cost), 2) AS avg_cost_per_patient
FROM patients
GROUP BY doctor
ORDER BY total_patients DESC;

-- SQL Task 17: Find patients aged above 40
-- WHERE age > 40 filters to show older patients.
SELECT patient_id, age, gender, disease, treatment_cost
FROM patients
WHERE age > 40;

-- SQL Task 18: Calculate total revenue for the hospital
-- SUM of all treatment_cost values gives total hospital income.
SELECT SUM(treatment_cost) AS total_hospital_revenue
FROM patients;

-- SQL Task 19: Find the percentage of patients per disease
-- Divides each disease count by total patient count and scales to %.
SELECT disease,
       COUNT(*) AS patient_count,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM patients), 2) AS percentage
FROM patients
GROUP BY disease
ORDER BY percentage DESC;
