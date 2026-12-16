# Project Demo Recording Script

**Project:** Salary and Hiring Trends by Department  
**Presenter:** Aishwarya Parashar (Class: ECE A)  
**Estimated Duration:** 5–6 Minutes

---

## Segment 1: Introduction & Problem Statement (0:00 – 0:50)
- **Visual:** Open `README.md` and `documentation/problem_statement.md`.
- **Narration:**
  > "Hello, my name is Aishwarya Parashar from ECE A. Today I am presenting my HR and Education data analytics project: *Salary and Hiring Trends by Department*. The goal of this project is to take a messy raw HR employee export of 437 records, clean and validate it in Python, analyze compensation and hiring patterns in Oracle SQL, manually verify every department average, and design an interactive 3-page Power BI dashboard."

## Segment 2: Python Data Cleaning & Data Quality Audit (0:50 – 2:10)
- **Visual:** Open `python/data_cleaning.py` and run it in terminal; show `documentation/data_quality_report.md`.
- **Narration:**
  > "Starting with `raw_hr_data.csv`, we intentionally had real-world defects: 8 duplicate Employee IDs (5 exact and 3 conflicting), 15 missing values, 5 future hire dates in 2028–2029, 4 invalid salaries including negative values and a 9.5 million typo, 21 inconsistent department spellings like 'hr' or 'CS', and mixed date/currency formats. Rather than silently deleting rows, `data_cleaning.py` logs every action, standardizes formats, imputes missing values using department-education medians, removes the 17 truly invalid or duplicate rows, and exports 420 clean records to `cleaned_hr_data.csv`."

## Segment 3: Exploratory Data Analysis & Visualizations (2:10 – 3:15)
- **Visual:** Open `python/analysis_notebook.ipynb` and show the generated charts in `visualizations/generated_charts/`.
- **Narration:**
  > "Using `exploratory_analysis.py`, we generated seven charts. Engineering leads with an average salary of $112,756.58, followed closely by Computer Science at $112,410.71, which also has the largest headcount at 84 employees. Student Services has the lowest average at $67,434.43. We also see a clear Q3 hiring peak in July, August, and September—peaking at 63 hires in August—and a strong upward salary progression from High School ($66.6K) to PhD ($120.1K)."

## Segment 4: Oracle SQL, RANK() vs. DENSE_RANK(), & Manual Verification (3:15 – 4:30)
- **Visual:** Open `sql/01_create_tables.sql`, `sql/03_analysis_queries.sql`, `sql/04_create_views.sql`, and `documentation/insights_summary.md`.
- **Narration:**
  > "In Oracle SQL, we defined both the `EMPLOYEES` table with strict `CHECK` constraints and a 4-table Star Schema (`FACT_EMPLOYEE`, `DIM_DEPARTMENT`, `DIM_EDUCATION`, `DIM_DATE`). Queries 6 and 7 demonstrate `RANK()` versus `DENSE_RANK()` on tied salaries: two employees tie at $152,000 for rank 1, and three tie at $146,000—where `RANK()` jumps to 3 and then 6, while `DENSE_RANK()` stays consecutive at 1, 2, and 3. Finally, we verified every department's `Total Salary / Employee Count` manually against SQL `AVG()`—matching with zero discrepancy."

## Segment 5: Power BI Dashboard Design & Conclusion (4:30 – 5:30)
- **Visual:** Open `powerbi/dax_measures.txt`, `powerbi/dashboard_guide.md`, and `documentation/database_schema.md`.
- **Narration:**
  > "For reporting, `powerbi/` contains all DAX measures—including `Salary Band`, `Overall Average Salary`, `RANKX`, and `Dim_Date`—along with a full blueprint for a 3-page dashboard: HR Overview, Salary Analysis, and Hiring Trends with cross-page slicers and Year-to-Month drill-down. Thank you for watching!"
