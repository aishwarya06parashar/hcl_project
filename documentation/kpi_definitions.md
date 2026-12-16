# KPI Definitions

**Project:** Salary and Hiring Trends by Department  
**Student:** Aishwarya Parashar (Class: ECE A)

| KPI Name | Business Definition | Formula / Logic | Observed Value (Cleaned Dataset) |
| :--- | :--- | :--- | :--- |
| **Total Employees** | Count of unique, validated active/recorded employees | `COUNT(Employee_ID)` / `COUNTROWS(Employees)` | `420` |
| **Total Departments** | Number of standardized organizational departments | `COUNT(DISTINCT Department)` | `6` |
| **Total Payroll** | Sum of annual salaries across all employees | `SUM(Salary)` | `$39,331,500.00` |
| **Overall Average Salary** | Mean annual salary across the organization | `SUM(Salary) / COUNT(Employee_ID)` | `$93,646.43` |
| **Median Salary** | 50th percentile annual salary (robust to skew) | `MEDIAN(Salary)` | `$93,500.00` |
| **Highest Salary** | Maximum annual salary in the dataset | `MAX(Salary)` | `$152,000.00` |
| **Lowest Salary** | Minimum annual salary in the dataset | `MIN(Salary)` | `$35,500.00` |
| **Department Average Salary** | Mean annual salary within each department | `AVG(Salary) GROUP BY Department` | `$67,434.43` to `$112,756.58` |
| **Employees Above Overall Avg** | Headcount earning strictly above `$93,646.43` | `COUNT` where `Salary > AVG(Salary)` | `207` (`49.29%`) |
| **Salary Band Share %** | Percentage of workforce in each compensation tier | `(Band Count / Total Employees) * 100` | Largest: `$80K - $99.9K` (`32.14%`) |
| **Monthly Hiring Count** | Number of employees hired in a given calendar month | `COUNT(Employee_ID)` grouped by `Hire_Date` month | Peak: `August` (`63` hires) |
| **Annual Hiring Volume** | Number of employees hired per calendar year | `COUNT(Employee_ID)` grouped by `Hire_Date` year | Peak: `2022` (`70` hires) |
| **Salary Rank (`RANK`)** | Position by descending salary with gaps after ties | `RANK() OVER (ORDER BY Salary DESC)` | Tied 1st -> next rank `3` |
| **Dense Salary Rank (`DENSE_RANK`)** | Position by descending salary without gaps after ties | `DENSE_RANK() OVER (ORDER BY Salary DESC)` | Tied 1st -> next rank `2` |
