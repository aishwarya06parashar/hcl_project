-- ============================================================================
-- 04_create_views.sql
-- Project: Salary and Hiring Trends by Department
-- Author: Aishwarya Parashar (ECE A)
-- Database: Oracle SQL (19c / 21c / XE)
-- Description: Creates reusable analytical views for reporting and Power BI.
-- ============================================================================

-- 1. View: Department-wise Average Salary & Compensation Summary
CREATE OR REPLACE VIEW VW_DEPT_AVG_SALARY AS
SELECT
    Department,
    COUNT(*)                  AS Employee_Count,
    SUM(Salary)               AS Total_Salary,
    ROUND(AVG(Salary), 2)     AS Avg_Salary,
    MIN(Salary)               AS Min_Salary,
    MAX(Salary)               AS Max_Salary
FROM EMPLOYEES
GROUP BY Department;

-- 2. View: Employee Salary Rankings (Global & Departmental)
CREATE OR REPLACE VIEW VW_EMPLOYEE_SALARY_RANK AS
SELECT
    Employee_ID,
    Employee_Name,
    Department,
    Job_Title,
    Education_Level,
    Salary,
    RANK()       OVER (ORDER BY Salary DESC)                        AS Overall_Rank,
    DENSE_RANK() OVER (ORDER BY Salary DESC)                        AS Overall_Dense_Rank,
    DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Dept_Dense_Rank
FROM EMPLOYEES;

-- 3. View: Monthly and Yearly Hiring Trends
CREATE OR REPLACE VIEW VW_MONTHLY_HIRING_TRENDS AS
SELECT
    EXTRACT(YEAR FROM Hire_Date)      AS Hire_Year,
    EXTRACT(MONTH FROM Hire_Date)     AS Hire_Month_Num,
    TO_CHAR(Hire_Date, 'Mon')         AS Hire_Month_Name,
    TO_CHAR(Hire_Date, 'YYYY-MM')     AS Year_Month,
    Department,
    COUNT(*)                          AS Employees_Hired
FROM EMPLOYEES
GROUP BY
    EXTRACT(YEAR FROM Hire_Date),
    EXTRACT(MONTH FROM Hire_Date),
    TO_CHAR(Hire_Date, 'Mon'),
    TO_CHAR(Hire_Date, 'YYYY-MM'),
    Department;

-- 4. View: Salary Band Analysis
CREATE OR REPLACE VIEW VW_SALARY_BAND_ANALYSIS AS
SELECT
    Salary_Band,
    Band_Sort_Order,
    COUNT(*)                                          AS Employee_Count,
    ROUND(AVG(Salary), 2)                             AS Avg_Band_Salary,
    ROUND(RATIO_TO_REPORT(COUNT(*)) OVER () * 100, 2) AS Workforce_Pct
FROM (
    SELECT
        Salary,
        CASE
            WHEN Salary <  60000 THEN 'Under $60K'
            WHEN Salary <  80000 THEN '$60K - $79.9K'
            WHEN Salary < 100000 THEN '$80K - $99.9K'
            WHEN Salary < 120000 THEN '$100K - $119.9K'
            ELSE '$120K+'
        END AS Salary_Band,
        CASE
            WHEN Salary <  60000 THEN 1
            WHEN Salary <  80000 THEN 2
            WHEN Salary < 100000 THEN 3
            WHEN Salary < 120000 THEN 4
            ELSE 5
        END AS Band_Sort_Order
    FROM EMPLOYEES
)
GROUP BY Salary_Band, Band_Sort_Order;

-- Quick verification queries on created views
SELECT * FROM VW_DEPT_AVG_SALARY ORDER BY Avg_Salary DESC;
SELECT * FROM VW_EMPLOYEE_SALARY_RANK WHERE Overall_Dense_Rank <= 5 ORDER BY Overall_Rank, Employee_ID;
SELECT * FROM VW_SALARY_BAND_ANALYSIS ORDER BY Band_Sort_Order;
