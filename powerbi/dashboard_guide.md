# Power BI Dashboard Implementation Guide

**Project:** Salary and Hiring Trends by Department  
**Student:** Aishwarya Parashar (Class: ECE A)

> **Environment Note:** Power BI Desktop is not installed/automated in the current build environment, so no `.pbix` binary file was fabricated. Instead, this folder provides the exact DAX measures ([dax_measures.txt](./dax_measures.txt)), data model design, and a step-by-step guide to assemble the 3-page dashboard in Power BI Desktop from [cleaned_hr_data.csv](../dataset/cleaned_hr_data.csv) or the Oracle SQL views.

---

## 1. Data Loading & Star Schema Setup

### Option A: Connect via Cleaned CSV
1. Open **Power BI Desktop** -> **Get Data** -> **Text/CSV**.
2. Select `dataset/cleaned_hr_data.csv` -> click **Transform Data**.
3. Verify column data types in Power Query:
   - `Employee_ID`, `Employee_Name`, `Department`, `Job_Title`, `Education_Level`, `Employment_Status`: **Text**
   - `Salary`: **Fixed Decimal Number** (Currency, `$`)
   - `Hire_Date`: **Date**
   - `Experience_Years`: **Whole Number**
4. Click **Close & Apply**.

### Option B: Connect via Oracle Database
1. **Get Data** -> **Database** -> **Oracle database**.
2. Import `EMPLOYEES`, `DIM_DEPARTMENT`, `DIM_EDUCATION`, `DIM_DATE`, and `FACT_EMPLOYEE` (or the analytical views `VW_DEPT_AVG_SALARY`, `VW_EMPLOYEE_SALARY_RANK`, `VW_MONTHLY_HIRING_TRENDS`, `VW_SALARY_BAND_ANALYSIS`).

### Date Table & Relationships
1. Create the `Dim_Date` calculated table using the DAX expression in `dax_measures.txt`.
2. Mark `Dim_Date` as a **Date Table** (`Dim_Date[Date]`).
3. Create a **Many-to-One (`* : 1`)** active relationship from `Employees[Hire_Date]` to `Dim_Date[Date]`.
4. Add calculated columns (`Salary Band`, `Salary Band Sort`, `Education Sort Order`) to `Employees` and set **Sort by Column** so `Salary Band` sorts by `Salary Band Sort` and `Education_Level` sorts by `Education Sort Order`.
5. Create a hierarchy in `Dim_Date`: **Year -> MonthName** (sorted by `MonthNum`) to enable drill-down.

---

## 2. Visual Theme & Design Standards

- **Canvas Size:** 16:9 (`1280 x 720 px`)
- **Primary Color Palette:**
  - Deep Navy: `#1A365D` (Headers, titles, high salary tiers)
  - Corporate Blue: `#2B6CB0` (Primary bars, line charts)
  - Teal Accent: `#319795` (Hiring volume & secondary comparison)
  - Soft Slate: `#EDF2F7` (Canvas background), `#FFFFFF` (Visual cards with 8px rounded corners)
- **Typography:** Segoe UI (`18 pt Bold` page header, `12 pt SemiBold` card titles, `24 pt Bold` KPI values)

---

## 3. Dashboard Page Specifications

### Page 1 – HR Overview
**Top KPI Card Row (5 Cards):**
1. **Total Employees** -> `[Total Employees]` (Expected: `420`)
2. **Average Salary** -> `[Average Salary]` formatted `$#,##0` (Expected: `$93,646`)
3. **Highest Salary** -> `[Highest Salary]` formatted `$#,##0` (Expected: `$152,000`)
4. **Total Departments** -> `[Total Departments]` (Expected: `6`)
5. **Avg Experience** -> `[Average Experience (Years)]` (or **Full-Time Share %**)

**Main Visuals:**
- **Monthly Hiring Count (Line & Area Chart):** Axis = `Dim_Date[MonthName]` (sorted by `MonthNum`), Values = `[Monthly Hiring Count]`.
- **Headcount by Department (Horizontal Bar Chart):** Axis = `Employees[Department]`, Values = `[Total Employees]`.
- **Employment Status Split (Donut Chart):** Legend = `Employees[Employment_Status]`, Values = `[Total Employees]`.

---

### Page 2 – Salary Analysis
**Top KPI Strip:** `[Average Salary]`, `[Median Salary]`, `[Overall Average Salary]`, `[Employees Above Overall Avg]` (`207`).

**Main Visuals:**
- **Average Salary by Department (Clustered Bar Chart):** Axis = `Employees[Department]`, Values = `[Average Salary]`, constant reference line at `[Overall Average Salary]` (`$93,646.43`).
- **Salary Distribution (Column Histogram):** Binned `Employees[Salary]` (bin size `$10,000`), Values = `[Total Employees]`.
- **Salary Band Analysis (Clustered Column Chart):** Axis = `Employees[Salary Band]`, Values = `[Total Employees]`, Tooltip = `[Average Salary]`.
- **Highest-Paid Employees (Table Visual):** Columns: `Employee_ID`, `Employee_Name`, `Department`, `Job_Title`, `Salary`, `[Employee Salary Rank (Dense)]`, sorted by `Salary` descending.
- **Department-Wise Salary Comparison (Matrix / Combo Chart):** Rows = `Department`, Values = `[Average Salary]`, `[Overall Average Salary]`, `[Salary Diff From Overall Avg]` with conditional formatting (green positive, red negative).

---

### Page 3 – Hiring Trends
**Main Visuals:**
- **Monthly Hiring Trends with Year-to-Month Drill-Down (Line Chart):** Axis = `Dim_Date[Year] -> Dim_Date[MonthName]` hierarchy, Values = `[Monthly Hiring Count]`. Enable drill-down icons on the visual header.
- **Year-Wise Hiring Trends (Column Chart):** Axis = `Dim_Date[Year]`, Values = `[Total Employees]`, Data labels ON.
- **Hiring Count by Department (Stacked Bar / Matrix):** Axis = `Dim_Date[Year]`, Legend = `Employees[Department]`, Values = `[Total Employees]`.
- **Hiring Trends by Education Level (Clustered Column / Ribbon Chart):** Axis = `Dim_Date[Year]`, Legend = `Employees[Education_Level]`, Values = `[Total Employees]`.

---

## 4. Interactive Slicers & Tooltips (Sync Across All Pages)

Place a consistent left/top slicer panel and use **View -> Sync Slicers**:
1. **Department Slicer:** Dropdown / multi-select (`Employees[Department]`)
2. **Education-Level Slicer:** Tile or dropdown (`Employees[Education_Level]`)
3. **Salary-Range Slicer:** Between slider (`Employees[Salary]`)
4. **Hire-Date Slicer:** Between date slider (`Dim_Date[Date]`)

**Custom Tooltips:** Add `[Median Salary]`, `[Total Payroll]`, `[Average Experience (Years)]`, and `[% Employees Above Avg]` to the **Tooltips** field well of every department and trend chart.
