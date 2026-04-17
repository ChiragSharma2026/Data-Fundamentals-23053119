-- ============================================================
-- MINI PROJECT 2: Student Performance Analysis
-- SQL Queries File
-- Dataset: students.csv
-- ============================================================

-- TABLE SETUP
CREATE TABLE IF NOT EXISTS students (
    student_id  INT PRIMARY KEY,
    name        VARCHAR(50),
    department  VARCHAR(10),
    math        INT,
    science     INT,
    programming INT,
    attendance  INT
);

INSERT INTO students VALUES
(1, 'Amit',  'CS', 78, 85, 90, 92),
(2, 'Riya',  'CS', 88, 79, 85, 90),
(3, 'Karan', 'IT', 65, 70, 72, 80),
(4, 'Pooja', 'IT', 92, 91, 95, 96),
(5, 'Rahul', 'CS', 55, 60, 58, 70);

-- ============================================================
-- ORIGINAL TASKS (Given)
-- ============================================================

-- SQL Task 1: Display all student records
-- Fetches every column and every row from the students table.
SELECT * FROM students;

-- SQL Task 2: Calculate average marks of each student
-- Averages the three subject scores per student using arithmetic.
SELECT student_id, name,
       ROUND((math + science + programming) / 3.0, 2) AS average_marks
FROM students;

-- SQL Task 3: Identify the top-performing student
-- Computes average marks and returns the student with the highest value.
SELECT name,
       ROUND((math + science + programming) / 3.0, 2) AS average_marks
FROM students
ORDER BY average_marks DESC
LIMIT 1;

-- SQL Task 4: Calculate department-wise average marks
-- Groups by department and averages all subject marks across students.
SELECT department,
       ROUND(AVG(math), 2)        AS avg_math,
       ROUND(AVG(science), 2)     AS avg_science,
       ROUND(AVG(programming), 2) AS avg_programming,
       ROUND(AVG((math + science + programming) / 3.0), 2) AS overall_avg
FROM students
GROUP BY department;

-- SQL Task 5: Identify students scoring below 60 marks in any subject
-- OR logic ensures any student failing at least one subject is flagged.
SELECT student_id, name, math, science, programming
FROM students
WHERE math < 60 OR science < 60 OR programming < 60;

-- SQL Task 6: Calculate overall class average
-- Flattens all subject scores across all students into a single average.
SELECT ROUND(AVG((math + science + programming) / 3.0), 2) AS class_average
FROM students;

-- ============================================================
-- ADDITIONAL TASKS (Added)
-- ============================================================

-- SQL Task 7: Count the number of students in each department
-- COUNT(*) with GROUP BY gives the headcount per department.
SELECT department, COUNT(*) AS student_count
FROM students
GROUP BY department;

-- SQL Task 8: Find the student with the highest attendance
-- Orders by attendance descending and picks the top row.
SELECT name, department, attendance
FROM students
ORDER BY attendance DESC
LIMIT 1;

-- SQL Task 9: Identify students with attendance below 85%
-- Filters using WHERE on the attendance column.
SELECT student_id, name, department, attendance
FROM students
WHERE attendance < 85;

-- SQL Task 10: Display students sorted by average marks (descending)
-- Computes average inline, sorts so best-performing students appear first.
SELECT name, department,
       ROUND((math + science + programming) / 3.0, 2) AS average_marks
FROM students
ORDER BY average_marks DESC;

-- SQL Task 11: Find the highest score in each subject across all students
-- MAX() per column gives the class topper's score in each subject.
SELECT 
    MAX(math)        AS highest_math,
    MAX(science)     AS highest_science,
    MAX(programming) AS highest_programming
FROM students;

-- SQL Task 12: Find students who scored above 80 in ALL three subjects
-- AND logic means all three conditions must be true simultaneously.
SELECT name, department, math, science, programming
FROM students
WHERE math > 80 AND science > 80 AND programming > 80;

-- SQL Task 13: Rank students by their average marks using RANK()
-- Window function RANK() assigns a rank without removing ties.
SELECT name, department,
       ROUND((math + science + programming) / 3.0, 2) AS average_marks,
       RANK() OVER (ORDER BY (math + science + programming) DESC) AS rank_position
FROM students;

-- SQL Task 14: Calculate the subject-wise class average for each subject
-- Computes AVG independently for each of the three subject columns.
SELECT 
    ROUND(AVG(math), 2)        AS class_avg_math,
    ROUND(AVG(science), 2)     AS class_avg_science,
    ROUND(AVG(programming), 2) AS class_avg_programming
FROM students;

-- SQL Task 15: Find the topper of each department
-- Subquery computes max average per department; outer query matches names.
SELECT s.name, s.department,
       ROUND((s.math + s.science + s.programming) / 3.0, 2) AS average_marks
FROM students s
WHERE (s.math + s.science + s.programming) = (
    SELECT MAX(s2.math + s2.science + s2.programming)
    FROM students s2
    WHERE s2.department = s.department
);

-- SQL Task 16: Classify students as Pass or Fail
-- CASE expression applies conditional logic: below 60 in any subject = Fail.
SELECT name, math, science, programming,
       CASE
           WHEN math < 60 OR science < 60 OR programming < 60 THEN 'Fail'
           ELSE 'Pass'
       END AS result
FROM students;

-- SQL Task 17: Find students with above-average attendance
-- Subquery calculates the class average attendance; outer query filters above it.
SELECT name, department, attendance
FROM students
WHERE attendance > (SELECT AVG(attendance) FROM students);

-- SQL Task 18: Show total marks scored by each student
-- Adds the three subject columns to get a total out of 300.
SELECT student_id, name, (math + science + programming) AS total_marks_out_of_300
FROM students
ORDER BY total_marks_out_of_300 DESC;

-- SQL Task 19: Compute the correlation proxy between attendance and average marks
-- Compares attendance to average marks per student to spot a trend.
SELECT name,
       attendance,
       ROUND((math + science + programming) / 3.0, 2) AS average_marks
FROM students
ORDER BY attendance DESC;
