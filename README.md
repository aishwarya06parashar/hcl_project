# Salary and Hiring Trends by Department

**Student Name:** Aishwarya Parashar  
**Class:** ECE A  
**Roll No:** 2500320310011  

---

## 1. Project Overview

**Salary and Hiring Trends by Department** is an end-to-end HR and Education data analytics project built using **Python**, **Oracle SQL**, and **Power BI**. Starting from a raw, defect-laden HR employee dataset (`437` records), the project demonstrates systematic data auditing and cleaning, exploratory statistical analysis, SQL window-function ranking (`RANK()` vs. `DENSE_RANK()`), manual-to-SQL payroll verification, star-schema data modeling, and a 3-page interactive executive dashboard design.

---

## 2. Student Information

- **Name:** Aishwarya Parashar
- **Class:** ECE A
- **Roll No:** 2500320310011

---

## 3. Problem Statement

Organizations in the HR and Education domain frequently maintain employee records across spreadsheets and legacy exports containing duplicate IDs, inconsistent department names, mixed date formats, missing values, future hire dates, and invalid compensation entries. Without rigorous cleaning and validated SQL/BI reporting, HR leadership cannot accurately benchmark departmental pay, verify compensation fairness across education levels, or anticipate seasonal hiring peaks.

See [documentation/problem_statement.md](documentation/problem_statement.md) for the full problem definition.

---

## 4. Project Objectives

1. Analyze employee salary distributions across departments.
2. Calculate average, minimum, maximum, and total salaries per department.
3. Rank employees based on salary and highlight ties.
4. Demonstrate the behavioral difference between Oracle SQL `RANK()` and `DENSE_RANK()`.
5. Identify monthly and yearly hiring trends using `Hire_Date`.
6. Clean, standardize, and validate the HR dataset using Python (`Pandas` & `NumPy`).
7. Create salary band visualizations and department comparisons (`Matplotlib` & `Seaborn`).
8. Design an interactive 3-page Power BI dashboard with DAX measures and slicers.
9. Identify, fix, and transparently document every data-quality issue without silent record drops.

---

## 5. Tools and Technologies Used

| Category | Tools / Technologies | Purpose |
| :--- | :--- | :--- |
| **Programming & Cleaning** | Python 3, Pandas, NumPy | Dataset generation, data cleaning, imputation, validation, manual calculations |
| **Visualization** | Matplotlib, Seaborn, Jupyter Notebook | Statistical charts, distribution plots, salary bands, hiring trend visuals |
| **Database & Querying** | Oracle SQL (DDL, DML, Window Functions, Views) | Relational schema, star schema, analytical queries, reusable reporting views |
| **BI & Reporting** | Power BI Desktop, Power Query, DAX | Interactive 3-page dashboard design, KPI measures, dynamic slicers |
| **Documentation** | Markdown, Mermaid ER Diagrams | Data quality report, KPI glossary, schema docs, demo recording script |

---

## 6. Dataset Description

The project uses a realistic synthetic HR & Education dataset (`dataset/raw_hr_data.csv` -> `dataset/cleaned_hr_data.csv`) spanning **6 departments** (`Engineering`, `Computer Science`, `Academic Affairs`, `Finance`, `Human Resources`, `Student Services`) and **4 education levels** (`High School`, `Bachelor's`, `Master's`, `PhD`) for hires between **2018 and 2026**.

| Column | Data Type | Description |
| :--- | :--- | :--- |
| `Employee_ID` | String (`VARCHAR2(15)`) | Unique employee identifier (`EMP1001`–`EMP1420`) |
| `Employee_Name` | String (`VARCHAR2(100)`) | Full name of employee |
| `Department` | String (`VARCHAR2(60)`) | Standardized department name (6 departments) |
| `Job_Title` | String (`VARCHAR2(80)`) | Role within the department (e.g., Associate Professor, Financial Analyst) |
| `Education_Level` | String (`VARCHAR2(30)`) | Highest qualification (`High School`, `Bachelor's`, `Master's`, `PhD`) |
| `Salary` | Numeric (`NUMBER(10,2)`) | Annual salary in USD (`$35,500.00` – `$152,000.00`) |
| `Hire_Date` | Date (`YYYY-MM-DD`) | Official hiring date (`2018` – `2026`) |
| `Employment_Status` | String (`VARCHAR2(20)`) | Work arrangement (`Full-Time`, `Part-Time`, `Contract`) |
| `Experience_Years` | Integer (`NUMBER(3)`) | Total professional experience in years (`0` – `28`) |

- **Raw Records:** `437`
- **Cleaned Records:** `420`

---

## 7. Project Workflow

```text
raw_hr_data.csv (437 rows)
        │
        ▼
[1] Python Cleaning (data_cleaning.py) ──► Data Quality Report (17 removed, 50 cells fixed)
        │
        ▼
cleaned_hr_data.csv (420 rows)
        ├──► [2] Python EDA & Notebook ──► 7 Charts + Manual Dept Averages
        ├──► [3] Oracle SQL Scripts    ──► EMPLOYEES + Star Schema + 10 Queries + 4 Views
        └──► [4] Power BI Model & DAX  ──► 3-Page Interactive Dashboard Design
```

---

## 8. Python Data-Cleaning Methodology

Implemented in [python/data_cleaning.py](python/data_cleaning.py):
1. **Inspection:** Loaded `437` rows and checked `dtypes` and missing value counts.
2. **Text & Department Standardization:** Trimmed whitespace and mapped `21` non-standard variants (`hr`, `H.R.`, `CS`, `Comp Sci`, `ENGG`, `Fin`, etc.) to `6` canonical department names.
3. **Type & Format Correction:** Stripped `$` and `,` from `6` salary strings and converted `Salary` to numeric; parsed `8` mixed-format dates (`YYYY/MM/DD`, `DD-MM-YYYY`) into ISO `YYYY-MM-DD`.
4. **Duplicate Handling:** Detected and removed `5` exact duplicate rows (`EMP1011`–`EMP1015`) and `3` conflicting duplicate `Employee_ID` entries (`EMP1021`–`EMP1023`), retaining primary records.
5. **Future Hire Date Removal:** Detected and removed `5` rows (`EMP1421`–`EMP1425`) with `Hire_Date > 2026-12-15` (dates in 2028–2029).
6. **Salary Validation:** Removed `4` invalid salary records (`EMP1426`: `-48,000`, `EMP1427`: `-65,000`, `EMP1428`: `0`, `EMP1429`: `9,500,000`).
7. **Missing Value Imputation:** Imputed `15` missing cells without dropping valid employees (`Education_Level` via department mode, `Employment_Status` via overall mode, `Experience_Years` via department median, `Salary` via `Department + Education_Level` median).
8. **Export:** Verified `0` nulls, `420` unique `Employee_ID`s, and saved `dataset/cleaned_hr_data.csv`.

---

## 9. Oracle SQL Implementation

All Oracle SQL scripts are located in `sql/`:
- [sql/01_create_tables.sql](sql/01_create_tables.sql): Creates `EMPLOYEES` with `PRIMARY KEY`, `NOT NULL`, and `CHECK` constraints, plus the 4-table Star Schema (`DIM_DEPARTMENT`, `DIM_EDUCATION`, `DIM_DATE`, `FACT_EMPLOYEE`).
- [sql/02_load_data.sql](sql/02_load_data.sql): Provides SQL Developer CSV import steps, SQL*Loader (`.ctl`) template, sample `INSERT`, and Star Schema population `INSERT ... SELECT` statements.
- [sql/03_analysis_queries.sql](sql/03_analysis_queries.sql): Contains all **10 analytical queries** (average/min/max/count by department, above-average earners, `RANK()`, `DENSE_RANK()`, monthly & year-month hiring trends, department vs. company benchmark, and `CASE`-based salary bands).
- [sql/04_create_views.sql](sql/04_create_views.sql): Creates `VW_DEPT_AVG_SALARY`, `VW_EMPLOYEE_SALARY_RANK`, `VW_MONTHLY_HIRING_TRENDS`, and `VW_SALARY_BAND_ANALYSIS`.

> **Testing Note:** Oracle Database is not installed in the local execution environment; Oracle DDL/DML/queries follow standard Oracle 19c/21c syntax and all analytical logic (`GROUP BY`, `AVG`, `CASE`, `RANK()`, `DENSE_RANK()`) was cross-verified via SQLite + Python against `cleaned_hr_data.csv`.

---

## 10. Explanation of `RANK()` and `DENSE_RANK()`

Both are SQL window functions that assign rankings across ordered rows, differing in how they number rows immediately *after* a tie:
- **`RANK()`** assigns the same rank to tied rows and **skips** subsequent rank numbers equal to the tie count (e.g., `1, 1, 3, 3, 3, 6...`).
- **`DENSE_RANK()`** assigns the same rank to tied rows **without leaving gaps** (e.g., `1, 1, 2, 2, 2, 3...`).

**Observed Example from the Dataset (Top Salaries):**

| Employee_ID | Employee_Name | Department | Salary ($) | `RANK()` | `DENSE_RANK()` |
| :--- | :--- | :--- | ---: | :---: | :---: |
| EMP1002 | Sanya Desai | Engineering | $152,000 | 1 | 1 |
| EMP1004 | Sanya Singh | Computer Science | $152,000 | 1 | 1 |
| EMP1005 | Ananya Kapoor | Computer Science | $146,000 | **3** | **2** |
| EMP1014 | Vidya Reddy | Engineering | $146,000 | **3** | **2** |
| EMP1018 | Omkar Saxena | Engineering | $146,000 | **3** | **2** |
| EMP1029 | Sneha Sharma | Computer Science | $145,000 | **6** | **3** |

---

## 11. Power BI Dashboard Features

Designed across 3 pages in [powerbi/dashboard_guide.md](powerbi/dashboard_guide.md) using the DAX measures in [powerbi/dax_measures.txt](powerbi/dax_measures.txt):
- **Page 1 – HR Overview:** KPI cards (`420` Total Employees, `$93,646` Average Salary, `$152,000` Highest Salary, `6` Departments), monthly hiring count trend, headcount by department, and employment status split.
- **Page 2 – Salary Analysis:** Average salary by department with overall average reference line (`$93,646.43`), salary histogram, salary band distribution, top-paid employee ranking table, and department vs. company average variance.
- **Page 3 – Hiring Trends:** Year-to-Month drill-down line chart, annual hiring bar chart (`2018–2026`), department hiring breakdown, and hiring by education level.
- **Interactive Slicers:** Department, Education Level, Salary Range, and Hire Date synced across all pages, plus rich hover tooltips.

> **Note:** Power BI Desktop automation is unavailable in this environment, so no dummy `.pbix` file was created. All DAX measures, data model instructions, and CSV/SQL view inputs are ready for one-click import into Power BI Desktop.

---

## 12. KPI Definitions

Full definitions and formulas are documented in [documentation/kpi_definitions.md](documentation/kpi_definitions.md):
- **Total Employees:** `420`
- **Total Payroll:** `$39,331,500.00`
- **Overall Average Salary:** `$93,646.43`
- **Median Salary:** `$93,500.00`
- **Salary Range:** `$35,500.00` – `$152,000.00`
- **Employees Above Overall Average:** `207` (`49.29%`)

---

## 13. Database Schema / Star Schema Diagram

```mermaid
erDiagram
    DIM_DEPARTMENT ||--o{ FACT_EMPLOYEE : "has employees"
    DIM_EDUCATION  ||--o{ FACT_EMPLOYEE : "qualifies"
    DIM_DATE       ||--o{ FACT_EMPLOYEE : "hired on"

    DIM_DEPARTMENT {
        NUMBER Department_Key PK
        VARCHAR2 Department_Name
    }

    DIM_EDUCATION {
        NUMBER Education_Key PK
        VARCHAR2 Education_Level
        NUMBER Education_Rank
    }

    DIM_DATE {
        NUMBER Date_Key PK
        DATE Full_Date
        NUMBER Hire_Year
        NUMBER Hire_Quarter
        NUMBER Hire_Month_Num
        VARCHAR2 Hire_Month_Name
    }

    FACT_EMPLOYEE {
        VARCHAR2 Employee_ID PK
        VARCHAR2 Employee_Name
        NUMBER Department_Key FK
        NUMBER Education_Key FK
        NUMBER Date_Key FK
        VARCHAR2 Job_Title
        VARCHAR2 Employment_Status
        NUMBER Salary
        NUMBER Experience_Years
    }
```

Full table and constraint documentation: [documentation/database_schema.md](documentation/database_schema.md).

---

## 14. Data-Quality Issues and Solutions

| Issue | Count | Solution Applied |
| :--- | :---: | :--- |
| Duplicate `Employee_ID`s | 8 rows | Removed 5 exact duplicates & 3 conflicting duplicate rows |
| Missing Values | 15 cells | Imputed via group medians (`Dept + Edu` for Salary) and modes |
| Future Hire Dates (`> 2026-12-15`) | 5 rows | Removed 2028–2029 future-dated records (`EMP1421`–`EMP1425`) |
| Invalid Salaries (`<=0` or `>500K`) | 4 rows | Removed negative (`-48K`, `-65K`), zero (`0`), and typo (`9.5M`) rows |
| Inconsistent Department Names | 21 rows | Trimmed spaces and mapped variants to 6 standard names |
| Salary Text & Mixed Dates | 14 cells | Stripped `$`/`,` to numeric; standardized dates to `YYYY-MM-DD` |

Full audit log: [documentation/data_quality_report.md](documentation/data_quality_report.md).

---

## 15. Key Findings, Insights & Manual Salary Verification

### Manual vs. SQL Department Average Verification

| Department | Total Salary ($) | Employees | Manual Avg ($) | SQL Avg ($) | Difference ($) |
| :--- | ---: | :---: | ---: | ---: | :---: |
| **Engineering** | $8,569,500.00 | 76 | $112,756.58 | $112,756.58 | $0.00 |
| **Computer Science** | $9,442,500.00 | 84 | $112,410.71 | $112,410.71 | $0.00 |
| **Academic Affairs** | $6,204,000.00 | 67 | $92,597.01 | $92,597.01 | $0.00 |
| **Finance** | $5,465,500.00 | 62 | $88,153.23 | $88,153.23 | $0.00 |
| **Human Resources** | $5,536,500.00 | 70 | $79,092.86 | $79,092.86 | $0.00 |
| **Student Services** | $4,113,500.00 | 61 | $67,434.43 | $67,434.43 | $0.00 |

### Summary Highlights
- **Highest Avg Salary:** **Engineering** (`$112,756.58`), closely followed by **Computer Science** (`$112,410.71`).
- **Lowest Avg Salary:** **Student Services** (`$67,434.43`).
- **Largest Department:** **Computer Science** (`84` employees, `20.00%` of staff).
- **Peak Hiring Month:** **August** (`63` hires), part of a Q3 (Jul–Sep) surge accounting for `43.81%` of all hires.
- **Most Common Salary Band:** **$80K – $99.9K** (`135` employees, `32.14%`).
- **Education Impact:** Average salary rises consistently from High School (`$66,602.94`) -> Bachelor's (`$81,834.42`) -> Master's (`$99,135.80`) -> PhD (`$120,064.29`).

Full analysis: [documentation/insights_summary.md](documentation/insights_summary.md).

---

## 16. Instructions to Execute the Project

### 1. Python Cleaning & EDA
```bash
pip install -r requirements.txt
python python/data_cleaning.py
python python/exploratory_analysis.py
```

### 2. Jupyter Notebook
```bash
jupyter notebook python/analysis_notebook.ipynb
```

### 3. Oracle SQL
1. Connect to Oracle SQL Developer or SQL*Plus.
2. Run `sql/01_create_tables.sql` to create `EMPLOYEES` and the Star Schema.
3. Import `dataset/cleaned_hr_data.csv` into `EMPLOYEES` and run `sql/02_load_data.sql`.
4. Execute `sql/03_analysis_queries.sql` and `sql/04_create_views.sql`.

### 4. Power BI
Follow [powerbi/dashboard_guide.md](powerbi/dashboard_guide.md) to load `dataset/cleaned_hr_data.csv` and paste measures from [powerbi/dax_measures.txt](powerbi/dax_measures.txt).

---

## 17. Visualizations & Dashboard Charts

| Average Salary by Department | Salary Distribution |
| :---: | :---: |
| ![Average Salary by Department](visualizations/generated_charts/01_avg_salary_by_department.png) | ![Salary Distribution](visualizations/generated_charts/02_salary_distribution.png) |

| Employee Headcount by Department | Monthly & Yearly Hiring Trends |
| :---: | :---: |
| ![Employee Count by Department](visualizations/generated_charts/03_employee_count_by_department.png) | ![Hiring Trends](visualizations/generated_charts/04_hiring_trends_by_month.png) |

| Education-Level Distribution & Pay | Salary Band Distribution |
| :---: | :---: |
| ![Education Level Distribution](visualizations/generated_charts/05_education_level_distribution.png) | ![Salary Bands](visualizations/generated_charts/06_salary_bands_distribution.png) |

![Salary Range by Department](visualizations/generated_charts/07_salary_by_department_boxplot.png)

---

## 18. Project Folder Structure

```text
Salary-and-Hiring-Trends/
│
├── README.md
├── requirements.txt
│
├── dataset/
│   ├── raw_hr_data.csv
│   └── cleaned_hr_data.csv
│
├── python/
│   ├── generate_dataset.py
│   ├── data_cleaning.py
│   ├── exploratory_analysis.py
│   └── analysis_notebook.ipynb
│
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_load_data.sql
│   ├── 03_analysis_queries.sql
│   └── 04_create_views.sql
│
├── powerbi/
│   ├── dax_measures.txt
│   └── dashboard_guide.md
│
├── documentation/
│   ├── problem_statement.md
│   ├── kpi_definitions.md
│   ├── database_schema.md
│   ├── data_quality_report.md
│   ├── insights_summary.md
│   └── demo_script.md
│
└── visualizations/
    └── generated_charts/
        ├── 01_avg_salary_by_department.png
        ├── 02_salary_distribution.png
        ├── 03_employee_count_by_department.png
        ├── 04_hiring_trends_by_month.png
        ├── 05_education_level_distribution.png
        ├── 06_salary_bands_distribution.png
        └── 07_salary_by_department_boxplot.png
```

---

## 19. Conclusion

This project demonstrates a complete, auditable analytics workflow from raw HR data ingestion to executive reporting. Every data-quality issue was explicitly logged and resolved, every department compensation figure was cross-verified between Python, SQL, and manual math with `$0.00` discrepancy, and all analytical logic is packaged cleanly for reproducible execution in Python, Oracle SQL, and Power BI.
