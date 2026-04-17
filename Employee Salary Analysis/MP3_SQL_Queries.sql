-- ============================================================
-- MINI PROJECT 3: Employee Salary Analysis
-- SQL Queries File
-- Dataset: employees.csv
-- ============================================================

-- TABLE SETUP
CREATE TABLE IF NOT EXISTS employees (
    emp_id     INT PRIMARY KEY,
    name       VARCHAR(50),
    department VARCHAR(20),
    experience INT,
    salary     DECIMAL(10,2),
    city       VARCHAR(50)
);

INSERT INTO employees VALUES
(101, 'Anil',   'IT',      5, 60000, 'Pune'),
(102, 'Sunita', 'HR',      7, 55000, 'Mumbai'),
(103, 'Rohit',  'IT',      3, 45000, 'Pune'),
(104, 'Neha',   'Finance', 8, 70000, 'Nagpur'),
(105, 'Ajay',   'HR',      2, 35000, 'Mumbai');

-- ============================================================
-- ORIGINAL TASKS (Given)
-- ============================================================

-- SQL Task 1: Display all employee records
-- Fetches every row and column from the employees table.
SELECT * FROM employees;

-- SQL Task 2: Calculate average salary
-- AVG() computes the arithmetic mean of all salary values.
SELECT ROUND(AVG(salary), 2) AS average_salary
FROM employees;

-- SQL Task 3: Identify the highest-paid employee
-- Orders all employees by salary in descending order, returns top 1.
SELECT name, department, salary
FROM employees
ORDER BY salary DESC
LIMIT 1;

-- SQL Task 4: Calculate department-wise salary (total)
-- Groups rows by department and sums salaries for each group.
SELECT department, SUM(salary) AS total_salary
FROM employees
GROUP BY department
ORDER BY total_salary DESC;

-- SQL Task 5: Identify employees with experience greater than 5 years
-- WHERE clause filters rows where experience is strictly above 5.
SELECT emp_id, name, department, experience, salary
FROM employees
WHERE experience > 5;

-- ============================================================
-- ADDITIONAL TASKS (Added)
-- ============================================================

-- SQL Task 6: Count number of employees in each department
-- COUNT(*) with GROUP BY gives total headcount per department.
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department;

-- SQL Task 7: Find the minimum and maximum salary in the company
-- MIN and MAX return the lowest and highest salary values respectively.
SELECT MIN(salary) AS lowest_salary,
       MAX(salary) AS highest_salary
FROM employees;

-- SQL Task 8: Calculate average salary per department
-- Groups by department and uses AVG() to compute mean salary.
SELECT department, ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department
ORDER BY avg_salary DESC;

-- SQL Task 9: Find all employees located in a specific city (Pune)
-- WHERE filters records matching the city value exactly.
SELECT emp_id, name, department, salary
FROM employees
WHERE city = 'Pune';

-- SQL Task 10: Identify employees earning above the company average salary
-- Subquery inside WHERE computes the overall average; outer query filters above it.
SELECT name, department, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- SQL Task 11: Display employees sorted by salary in descending order
-- ORDER BY salary DESC shows highest-paid employees first.
SELECT emp_id, name, department, experience, salary
FROM employees
ORDER BY salary DESC;

-- SQL Task 12: Calculate the total payroll (sum of all salaries)
-- SUM() adds every salary value to give the total company payroll.
SELECT SUM(salary) AS total_payroll
FROM employees;

-- SQL Task 13: Find the employee with the least experience
-- ORDER BY experience ASC and LIMIT 1 returns the newest employee.
SELECT name, department, experience, salary
FROM employees
ORDER BY experience ASC
LIMIT 1;

-- SQL Task 14: Rank employees by salary using RANK() window function
-- RANK() over salary DESC assigns rank 1 to the highest earner.
SELECT name, department, salary,
       RANK() OVER (ORDER BY salary DESC) AS salary_rank
FROM employees;

-- SQL Task 15: Group employees into salary bands using CASE
-- CASE assigns a label based on the salary range each employee falls into.
SELECT name, department, salary,
       CASE
           WHEN salary >= 60000 THEN 'High'
           WHEN salary >= 45000 THEN 'Medium'
           ELSE 'Low'
       END AS salary_band
FROM employees;

-- SQL Task 16: Find the average experience per department
-- Groups by department and computes mean years of experience.
SELECT department, ROUND(AVG(experience), 1) AS avg_experience_years
FROM employees
GROUP BY department;

-- SQL Task 17: Show each employee's salary difference from the department average
-- Subquery computes the department average for comparison with each employee's salary.
SELECT e.name, e.department, e.salary,
       ROUND(e.salary - dept_avg.avg_sal, 2) AS diff_from_dept_avg
FROM employees e
JOIN (
    SELECT department, AVG(salary) AS avg_sal
    FROM employees
    GROUP BY department
) dept_avg ON e.department = dept_avg.department;

-- SQL Task 18: Count employees by city
-- Groups by city and counts how many employees are at each location.
SELECT city, COUNT(*) AS employee_count
FROM employees
GROUP BY city
ORDER BY employee_count DESC;

-- SQL Task 19: Find departments where total salary exceeds 80,000
-- HAVING filters GROUP BY results where total salary is above 80,000.
SELECT department, SUM(salary) AS total_salary
FROM employees
GROUP BY department
HAVING SUM(salary) > 80000;
