# Data Quality Report

**Project:** Salary and Hiring Trends by Department  
**Student:** Aishwarya Parashar (Class: ECE A)  
**Source File:** `dataset/raw_hr_data.csv`  
**Output File:** `dataset/cleaned_hr_data.csv`  
**Cleaning Script:** [python/data_cleaning.py](../python/data_cleaning.py)

---

## 1. Executive Summary

| Metric | Count | Notes |
| :--- | :---: | :--- |
| **Records Before Cleaning** | **437** | Raw HR export with intentional quality defects |
| **Total Records Removed** | **17** | Duplicates (`8`), future hire dates (`5`), invalid salaries (`4`) |
| **Records After Cleaning** | **420** | 100% unique `Employee_ID`, zero missing values, valid types |
| **In-Place Corrections / Imputations** | **50** | Department names (`21`), salary text (`6`), dates (`8`), missing cells (`15`) |

No records were silently dropped. Every removal and imputation was logged explicitly by `python/data_cleaning.py`.

---

## 2. Detailed Issue Breakdown

### 2.1 Duplicate Employee IDs (`8` records removed)
- **Exact Duplicates (`5` rows):** `EMP1011`, `EMP1012`, `EMP1013`, `EMP1014`, `EMP1015` appeared twice with identical values across every column.
  - *Action:* Dropped exact duplicate rows using `drop_duplicates(keep='first')`.
- **Conflicting Duplicate IDs (`3` rows):** `EMP1021`, `EMP1022`, `EMP1023` appeared twice with conflicting `Job_Title` (`Temp Specialist`, `Associate Analyst`, `Coordinator`) and temporary salary overrides.
  - *Action:* Retained the primary canonical employee record and removed the secondary conflicting entry.

### 2.2 Missing Values (`15` cells imputed, `0` rows removed)
- `Salary`: **5** missing values -> Imputed using the median salary of the employee's `Department` + `Education_Level` group (rounded to nearest `$500`).
- `Experience_Years`: **4** missing values -> Imputed using the `Department` median experience (rounded to whole years).
- `Education_Level`: **4** missing values -> Imputed using the `Department` mode.
- `Employment_Status`: **2** missing values -> Imputed using the overall dataset mode (`Full-Time`).

### 2.3 Future Hire Dates (`5` records removed)
- Using reference cutoff date `2026-12-15`, **5** records contained invalid future `Hire_Date` values in 2028–2029:
  - `EMP1421` (Aryan Verma) — `2028-03-15`
  - `EMP1422` (Meera Nair) — `2028-07-01`
  - `EMP1423` (Kabir Joshi) — `2028-11-20`
  - `EMP1424` (Nisha Kapoor) — `2029-01-10`
  - `EMP1425` (Rohan Patel) — `2029-05-05`
- *Action:* Removed from active historical workforce analysis to avoid distorting hiring trends.

### 2.4 Invalid Salary Values (`4` records removed)
- Salary validation enforced realistic annual bounds (`$0 < Salary <= $500,000`):
  - `EMP1426` (Sanya Gupta) — `-48000.0` (negative salary)
  - `EMP1427` (Vikram Rao) — `-65000.0` (negative salary)
  - `EMP1428` (Divya Menon) — `0.0` (zero salary)
  - `EMP1429` (Deepak Sharma) — `9500000.0` (extreme typo outlier)
- *Action:* Removed invalid records rather than guessing payroll amounts, preventing severe skew in department averages.

### 2.5 Inconsistent Department Names (`21` records standardized)
- Raw data contained casing differences, leading/trailing spaces, and abbreviations such as `hr`, `H.R.`, `Human Resource`, `Comp Sci`, `CS`, `Comp. Science`, `Eng`, `ENGG`, `Fin`, `Acad Affairs`, and `Student Serv`.
- *Action:* Trimmed whitespace and mapped all variants to 6 canonical names: `Academic Affairs`, `Computer Science`, `Engineering`, `Finance`, `Human Resources`, and `Student Services`.

### 2.6 Data Type & Formatting Issues (`14` cells corrected)
- **Salary String Formatting (`6` values):** Entries containing `$` and commas (e.g., `"$72,000"`, `"65,500"`) caused Pandas to load `Salary` as text (`str`/`object`). Stripped `$` and `,` and converted to numeric.
- **Mixed Date Formats (`8` values):** Dates formatted as `YYYY/MM/DD` and `DD-MM-YYYY` were parsed and standardized to ISO `YYYY-MM-DD`.

---

## 3. Summary Table: Issue, Impact, and Solution

| Data Quality Issue | Records / Cells Affected | Analytical Impact if Unfixed | Solution Implemented | Outcome |
| :--- | :---: | :--- | :--- | :--- |
| Duplicate `Employee_ID`s | 8 rows | Inflated headcount, violated Oracle PK constraint, skewed payroll totals | Removed 5 exact duplicates & 3 conflicting duplicate rows | 420 unique `Employee_ID`s |
| Missing Values | 15 cells | Null errors in aggregations, dropped rows in charts | Group-based median/mode imputation (`Dept + Edu` for Salary) | 0 missing cells |
| Future Hire Dates | 5 rows | False future hiring spikes (2028–2029) in trend charts | Flagged dates `> 2026-12-15` and removed rows | Valid 2018–2026 timeline |
| Invalid Salaries (`<=0` or `>500K`) | 4 rows | Corrupted mean salary (`9.5M` outlier) & failed SQL `CHECK` constraint | Removed 2 negative, 1 zero, and 1 `9.5M` outlier row | Realistic `$35.5K–$152K` range |
| Inconsistent Department Names | 21 rows | Fragmented `GROUP BY` buckets (e.g., `CS` vs `Computer Science`) | Normalized casing, trimmed whitespace, mapped aliases | 6 clean departments |
| Mixed Salary & Date Formatting | 14 cells | Failed numeric math and Oracle `TO_DATE` imports | Stripped `$`/`,` to numeric; standardized dates to `YYYY-MM-DD` | Clean numeric & date types |
