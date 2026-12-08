-- 1. Employee details with department names
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    e.job_title,
    d.department_name,
    e.salary
FROM employees e
JOIN departments d
ON e.department_id = d.department_id;


-- 2. Department-wise employee count
SELECT
    d.department_name,
    COUNT(e.employee_id) AS total_employees
FROM departments d
LEFT JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_name;


-- 3. Average salary by department
SELECT
    d.department_name,
    ROUND(AVG(e.salary), 2) AS average_salary
FROM employees e
JOIN departments d
ON e.department_id = d.department_id
GROUP BY d.department_name;


-- 4. Highest salary by department
SELECT
    d.department_name,
    MAX(e.salary) AS highest_salary
FROM employees e
JOIN departments d
ON e.department_id = d.department_id
GROUP BY d.department_name;


-- 5. Employee joining year analysis
SELECT
    EXTRACT(YEAR FROM joining_date) AS joining_year,
    COUNT(*) AS employees_joined
FROM employees
GROUP BY EXTRACT(YEAR FROM joining_date)
ORDER BY joining_year;


-- 6. Total salary expenditure by department
SELECT
    d.department_name,
    SUM(e.salary) AS total_salary
FROM employees e
JOIN departments d
ON e.department_id = d.department_id
GROUP BY d.department_name;
