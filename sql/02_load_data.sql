-- ============================================================================
-- 02_load_data.sql
-- Project: Salary and Hiring Trends by Department
-- Author: Aishwarya Parashar (ECE A)
-- Database: Oracle SQL (19c / 21c / XE)
-- Description: Instructions and SQL scripts for loading cleaned_hr_data.csv
--              into the EMPLOYEES table and populating the Star Schema tables.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- OPTION A: Oracle SQL Developer GUI Import (Recommended for Beginners)
-- ----------------------------------------------------------------------------
-- 1. Open Oracle SQL Developer and connect to your schema.
-- 2. In the Connections pane, expand Tables -> right-click EMPLOYEES -> Import Data...
-- 3. Browse and select: dataset/cleaned_hr_data.csv
-- 4. Format: csv | Header: Checked | Encoding: UTF-8 | Next
-- 5. Import Method: Insert | Next
-- 6. Verify column mapping:
--      Employee_ID       -> EMPLOYEE_ID
--      Employee_Name     -> EMPLOYEE_NAME
--      Department        -> DEPARTMENT
--      Job_Title         -> JOB_TITLE
--      Education_Level   -> EDUCATION_LEVEL
--      Salary            -> SALARY
--      Hire_Date         -> HIRE_DATE   (Set Date Format to: YYYY-MM-DD)
--      Employment_Status -> EMPLOYMENT_STATUS
--      Experience_Years  -> EXPERIENCE_YEARS
-- 7. Click Next -> Finish -> COMMIT.

-- ----------------------------------------------------------------------------
-- OPTION B: SQL*Loader (sqlldr) Control File Reference
-- Save the block below as load_employees.ctl and run:
--   sqlldr userid=username/password@ORCL control=load_employees.ctl log=load.log
-- ----------------------------------------------------------------------------
/*
LOAD DATA
INFILE '../dataset/cleaned_hr_data.csv'
INTO TABLE EMPLOYEES
APPEND
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
    Employee_ID,
    Employee_Name,
    Department,
    Job_Title,
    Education_Level,
    Salary,
    Hire_Date DATE "YYYY-MM-DD",
    Employment_Status,
    Experience_Years
)
*/

-- ----------------------------------------------------------------------------
-- OPTION C: Sample Manual INSERT Syntax Verification (Top 3 Rows)
-- (Uncomment only if testing without CSV import)
-- ----------------------------------------------------------------------------
/*
INSERT INTO EMPLOYEES (
    Employee_ID, Employee_Name, Department, Job_Title,
    Education_Level, Salary, Hire_Date, Employment_Status, Experience_Years
) VALUES (
    'EMP1001', 'Nikhil Rao', 'Human Resources', 'HR Generalist',
    'Bachelor''s', 63000.00, TO_DATE('2023-08-19', 'YYYY-MM-DD'), 'Full-Time', 3
);
COMMIT;
*/

-- ----------------------------------------------------------------------------
-- STEP 2: Populate Star Schema Tables from EMPLOYEES
-- Run this section AFTER loading cleaned_hr_data.csv into EMPLOYEES.
-- ----------------------------------------------------------------------------

-- 1. Populate DIM_DEPARTMENT
INSERT INTO DIM_DEPARTMENT (Department_Name)
SELECT DISTINCT Department
FROM EMPLOYEES
WHERE Department NOT IN (SELECT Department_Name FROM DIM_DEPARTMENT)
ORDER BY Department;

-- 2. Populate DIM_EDUCATION (with ordered academic rank)
INSERT INTO DIM_EDUCATION (Education_Level, Education_Rank)
SELECT DISTINCT
       Education_Level,
       CASE Education_Level
           WHEN 'High School' THEN 1
           WHEN 'Bachelor''s' THEN 2
           WHEN 'Master''s'  THEN 3
           WHEN 'PhD'         THEN 4
           ELSE 0
       END AS Education_Rank
FROM EMPLOYEES
WHERE Education_Level NOT IN (SELECT Education_Level FROM DIM_EDUCATION);

-- 3. Populate DIM_DATE
INSERT INTO DIM_DATE (
    Date_Key, Full_Date, Hire_Year, Hire_Quarter, Hire_Month_Num, Hire_Month_Name
)
SELECT DISTINCT
       TO_NUMBER(TO_CHAR(Hire_Date, 'YYYYMMDD')) AS Date_Key,
       Hire_Date                                 AS Full_Date,
       EXTRACT(YEAR FROM Hire_Date)              AS Hire_Year,
       TO_NUMBER(TO_CHAR(Hire_Date, 'Q'))        AS Hire_Quarter,
       EXTRACT(MONTH FROM Hire_Date)             AS Hire_Month_Num,
       TRIM(TO_CHAR(Hire_Date, 'Month'))         AS Hire_Month_Name
FROM EMPLOYEES
WHERE TO_NUMBER(TO_CHAR(Hire_Date, 'YYYYMMDD')) NOT IN (SELECT Date_Key FROM DIM_DATE);

-- 4. Populate FACT_EMPLOYEE
INSERT INTO FACT_EMPLOYEE (
    Employee_ID, Employee_Name, Department_Key, Education_Key,
    Date_Key, Job_Title, Employment_Status, Salary, Experience_Years
)
SELECT
    e.Employee_ID,
    e.Employee_Name,
    d.Department_Key,
    ed.Education_Key,
    dt.Date_Key,
    e.Job_Title,
    e.Employment_Status,
    e.Salary,
    e.Experience_Years
FROM EMPLOYEES e
JOIN DIM_DEPARTMENT d  ON e.Department = d.Department_Name
JOIN DIM_EDUCATION  ed ON e.Education_Level = ed.Education_Level
JOIN DIM_DATE       dt ON e.Hire_Date = dt.Full_Date;

COMMIT;

-- ----------------------------------------------------------------------------
-- STEP 3: Post-Load Verification Checks
-- ----------------------------------------------------------------------------
SELECT COUNT(*) AS Total_Loaded_Employees FROM EMPLOYEES;      -- Expected: 420
SELECT COUNT(*) AS Total_Departments      FROM DIM_DEPARTMENT; -- Expected: 6
SELECT COUNT(*) AS Total_Fact_Rows        FROM FACT_EMPLOYEE;  -- Expected: 420
