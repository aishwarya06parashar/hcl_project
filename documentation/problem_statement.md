# Problem Statement

**Project Title:** Salary and Hiring Trends by Department  
**Domain:** HR and Education  
**Student Name:** Aishwarya Parashar  
**Class:** ECE A  

---

## 1. Background

Educational institutions and knowledge-driven organizations rely on transparent compensation structures and predictable hiring pipelines to attract faculty, technical staff, and administrative talent. In practice, raw Human Resources (HR) exports often suffer from inconsistent department naming, mixed date formats, currency-formatted text in numeric fields, missing employee attributes, duplicate employee IDs, and erroneous future hire dates or invalid salary entries.

Without standardized cleaning, validation, and cross-checked analytics, leadership cannot reliably answer core workforce questions such as which departments carry the highest compensation costs, whether pay scales align with academic qualifications, or when seasonal hiring surges occur.

## 2. Problem Statement

Given an uncleaned HR and Education employee dataset (`437` raw records across `6` departments), design an end-to-end analytics pipeline using **Python**, **Oracle SQL**, and **Power BI** to:

1. Audit, document, and resolve all data-quality defects without silent record deletion.
2. Standardize and export a clean analytical dataset (`420` validated employee records).
3. Analyze salary distributions, compensation bands, and education-level pay progression across departments.
4. Rank employee salaries using SQL window functions (`RANK()` and `DENSE_RANK()`) to handle salary ties accurately.
5. Verify SQL-computed department averages against manual calculations.
6. Identify monthly and yearly hiring trends and specify an interactive 3-page Power BI executive dashboard.

## 3. Project Objectives

- Analyze salary distributions across different departments.
- Calculate average, minimum, maximum, and total salary for each department.
- Rank employees based on salary and demonstrate the difference between `RANK()` and `DENSE_RANK()`.
- Identify monthly and yearly hiring trends from `Hire_Date`.
- Clean and validate the HR salary dataset using Python (`Pandas`, `NumPy`).
- Create meaningful salary band visualizations (`Matplotlib`, `Seaborn`).
- Design an interactive Power BI dashboard with DAX measures and cross-page slicers.
- Identify and document all data-quality problems and cleaning decisions.
