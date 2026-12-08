-- Attrition share by department, with numerator and denominator
SELECT
    department,
    COUNT(*) AS employees,
    SUM(left_company) AS leavers,
    100.0 * AVG(left_company) AS attrition_pct
FROM fact
GROUP BY department;

-- Overtime and attrition within departments
SELECT
    department,
    overtime,
    COUNT(*) AS employees,
    100.0 * AVG(left_company) AS attrition_pct
FROM fact
GROUP BY department, overtime
ORDER BY department, overtime;

-- Descriptive comparison of compensation and tenure
SELECT
    attrition,
    AVG(income) AS average_income,
    AVG(tenure) AS average_tenure
FROM fact
GROUP BY attrition;
