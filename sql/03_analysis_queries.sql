-- ============================================================================
-- 03_analysis_queries.sql
-- Project: Salary and Hiring Trends by Department
-- Author: Aishwarya Parashar (ECE A)
-- Database: Oracle SQL (19c / 21c / XE)
-- Description: 10 analytical queries covering department salary metrics,
--              RANK() vs DENSE_RANK(), monthly hiring trends, salary bands,
--              and comparisons against the overall company average.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- Query 1: Average Salary by Department (with Total Payroll & Headcount)
-- ----------------------------------------------------------------------------
SELECT
    Department,
    COUNT(*)                  AS Employee_Count,
    SUM(Salary)               AS Total_Salary,
    ROUND(AVG(Salary), 2)     AS Avg_Salary
FROM EMPLOYEES
GROUP BY Department
ORDER BY Avg_Salary DESC;

-- ----------------------------------------------------------------------------
-- Query 2: Highest Salary by Department (and Top-Earning Employee(s))
-- ----------------------------------------------------------------------------
-- 2A. Summary per department
SELECT
    Department,
    MAX(Salary) AS Highest_Salary
FROM EMPLOYEES
GROUP BY Department
ORDER BY Highest_Salary DESC;

-- 2B. Top earner(s) in each department using DENSE_RANK()
SELECT
    Department,
    Employee_ID,
    Employee_Name,
    Job_Title,
    Salary
FROM (
    SELECT
        Department,
        Employee_ID,
        Employee_Name,
        Job_Title,
        Salary,
        DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Dept_Sal_Rank
    FROM EMPLOYEES
)
WHERE Dept_Sal_Rank = 1
ORDER BY Salary DESC, Department;

-- ----------------------------------------------------------------------------
-- Query 3: Lowest Salary by Department
-- ----------------------------------------------------------------------------
SELECT
    Department,
    MIN(Salary) AS Lowest_Salary
FROM EMPLOYEES
GROUP BY Department
ORDER BY Lowest_Salary ASC;

-- ----------------------------------------------------------------------------
-- Query 4: Employee Count and Workforce Share by Department
-- ----------------------------------------------------------------------------
SELECT
    Department,
    COUNT(*) AS Employee_Count,
    ROUND(RATIO_TO_REPORT(COUNT(*)) OVER () * 100, 2) AS Workforce_Pct
FROM EMPLOYEES
GROUP BY Department
ORDER BY Employee_Count DESC;

-- ----------------------------------------------------------------------------
-- Query 5: Employees Earning Above the Overall Average Salary
-- ----------------------------------------------------------------------------
SELECT
    Employee_ID,
    Employee_Name,
    Department,
    Job_Title,
    Education_Level,
    Salary,
    ROUND(Salary - (SELECT AVG(Salary) FROM EMPLOYEES), 2) AS Above_Avg_By
FROM EMPLOYEES
WHERE Salary > (SELECT AVG(Salary) FROM EMPLOYEES)
ORDER BY Salary DESC, Employee_ID;

-- ----------------------------------------------------------------------------
-- Query 6: Salary Ranking Using RANK()
-- Demonstrates rank gaps when employees share identical salaries.
-- ----------------------------------------------------------------------------
SELECT
    Employee_ID,
    Employee_Name,
    Department,
    Salary,
    RANK() OVER (ORDER BY Salary DESC) AS Salary_Rank,
    RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Dept_Rank
FROM EMPLOYEES
ORDER BY Salary DESC, Employee_ID
FETCH FIRST 15 ROWS ONLY;

-- ----------------------------------------------------------------------------
-- Query 7: Salary Ranking Using DENSE_RANK() vs RANK() Side-by-Side
-- Shows consecutive ranks (1, 1, 2, 2, 2, 3...) without skipping numbers.
-- ----------------------------------------------------------------------------
SELECT
    Employee_ID,
    Employee_Name,
    Department,
    Salary,
    RANK()       OVER (ORDER BY Salary DESC) AS Rank_With_Gaps,
    DENSE_RANK() OVER (ORDER BY Salary DESC) AS Dense_Rank_No_Gaps
FROM EMPLOYEES
ORDER BY Salary DESC, Employee_ID
FETCH FIRST 15 ROWS ONLY;

-- ----------------------------------------------------------------------------
-- Query 8: Monthly Hiring Trends
-- ----------------------------------------------------------------------------
-- 8A. Seasonal monthly hiring pattern (across all years combined)
SELECT
    EXTRACT(MONTH FROM Hire_Date)     AS Month_Number,
    TO_CHAR(Hire_Date, 'Mon')         AS Month_Name,
    COUNT(*)                          AS Employees_Hired
FROM EMPLOYEES
GROUP BY EXTRACT(MONTH FROM Hire_Date), TO_CHAR(Hire_Date, 'Mon')
ORDER BY Month_Number;

-- 8B. Chronological Year-Month hiring timeline
SELECT
    TO_CHAR(Hire_Date, 'YYYY-MM')     AS Hire_Year_Month,
    COUNT(*)                          AS Employees_Hired
FROM EMPLOYEES
GROUP BY TO_CHAR(Hire_Date, 'YYYY-MM')
ORDER BY Hire_Year_Month;

-- ----------------------------------------------------------------------------
-- Query 9: Department-Wise Salary Comparison vs. Company Average
-- ----------------------------------------------------------------------------
SELECT
    Department,
    COUNT(*)                                                          AS Employee_Count,
    ROUND(AVG(Salary), 2)                                             AS Dept_Avg_Salary,
    ROUND((SELECT AVG(Salary) FROM EMPLOYEES), 2)                     AS Overall_Avg_Salary,
    ROUND(AVG(Salary) - (SELECT AVG(Salary) FROM EMPLOYEES), 2)       AS Diff_From_Overall_Avg,
    CASE
        WHEN AVG(Salary) >= (SELECT AVG(Salary) FROM EMPLOYEES) THEN 'Above Overall Avg'
        ELSE 'Below Overall Avg'
    END AS Benchmark_Status
FROM EMPLOYEES
GROUP BY Department
ORDER BY Dept_Avg_Salary DESC;

-- ----------------------------------------------------------------------------
-- Query 10: Employees Grouped into Salary Bands
-- ----------------------------------------------------------------------------
SELECT
    Salary_Band,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(Salary), 2) AS Band_Avg_Salary,
    ROUND(RATIO_TO_REPORT(COUNT(*)) OVER () * 100, 2) AS Share_Pct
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
GROUP BY Salary_Band, Band_Sort_Order
ORDER BY Band_Sort_Order;
