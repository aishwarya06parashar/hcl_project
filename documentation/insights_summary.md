# Insights, Findings, and Manual Verification

**Project:** Salary and Hiring Trends by Department  
**Student:** Aishwarya Parashar (Class: ECE A)  
**Dataset:** `dataset/cleaned_hr_data.csv` (`420` validated employees)

---

## 1. Manual Salary Calculation vs. SQL Verification

To validate analytical accuracy, average salaries per department were calculated manually using:

$$\text{Manual Average Salary} = \frac{\text{Total Department Salary}}{\text{Number of Employees in Department}}$$

and compared against the SQL `AVG(Salary)` aggregation (`ROUND(AVG(Salary), 2)`).

| Department | Total Salary ($) | Number of Employees | Manually Calculated Avg ($) | SQL-Calculated Avg ($) | Difference ($) |
| :--- | ---: | :---: | ---: | ---: | :---: |
| **Engineering** | $8,569,500.00 | 76 | $112,756.58 | $112,756.58 | $0.00 |
| **Computer Science** | $9,442,500.00 | 84 | $112,410.71 | $112,410.71 | $0.00 |
| **Academic Affairs** | $6,204,000.00 | 67 | $92,597.01 | $92,597.01 | $0.00 |
| **Finance** | $5,465,500.00 | 62 | $88,153.23 | $88,153.23 | $0.00 |
| **Human Resources** | $5,536,500.00 | 70 | $79,092.86 | $79,092.86 | $0.00 |
| **Student Services** | $4,113,500.00 | 61 | $67,434.43 | $67,434.43 | $0.00 |
| **Organization Total / Overall** | **$39,331,500.00** | **420** | **$93,646.43** | **$93,646.43** | **$0.00** |

**Verification Result:** Manual calculations and SQL `AVG()` results match **with zero discrepancy ($0.00)** across all six departments.

---

## 2. Key Analytical Findings

### 2.1 Which department has the highest average salary?
- **Engineering** has the highest average annual salary at **$112,756.58** (76 employees, `$19,110.15` above the company average of `$93,646.43`).
- **Computer Science** is a very close second at **$112,410.71** (84 employees, `$18,764.29` above overall average) and accounts for the largest departmental payroll (**$9,442,500.00**).

### 2.2 Which department has the lowest average salary?
- **Student Services** has the lowest average salary at **$67,434.43** (61 employees, `$26,212.00` below the overall average), with salaries ranging from `$35,500.00` to `$96,000.00`.

### 2.3 Which department has the most employees?
- **Computer Science** has the largest headcount with **84 employees** (`20.00%` of the workforce), followed by **Engineering** (`76` employees, `18.10%`) and **Human Resources** (`70` employees, `16.67%`).

### 2.4 Which month has the highest hiring activity?
- **August** recorded the highest hiring volume with **63 hires** (`15.00%` of all hires), followed closely by **September** (**62 hires**) and **July** (**59 hires**).
- Combined, the **July–September (Q3)** window accounts for **184 hires (`43.81%`)**, reflecting a strong pre-academic-year recruitment surge, while **December** is the quietest month (**21 hires**).
- Across years (`2018–2026`), **2022** had the highest annual hiring volume (**70 hires**).

### 2.5 What salary ranges are most common?
- The most common compensation band is **$80K – $99.9K**, containing **135 employees (`32.14%`)**.
- The second most common band is **$100K – $119.9K** with **109 employees (`25.95%`)**.
- Together, nearly **58.1%** of the workforce earns between `$80,000` and `$119,999`, while **207 employees (`49.29%`)** earn strictly above the overall average (`$93,646.43`).

| Salary Band | Employee Count | Share (%) | Band Average Salary ($) |
| :--- | :---: | :---: | ---: |
| Under $60K | 30 | 7.14% | $52,483.33 |
| $60K - $79.9K | 88 | 20.95% | $70,732.95 |
| $80K - $99.9K | 135 | 32.14% | $89,618.52 |
| $100K - $119.9K | 109 | 25.95% | $109,192.66 |
| $120K+ | 58 | 13.81% | $129,862.07 |

### 2.6 How does education level relate to salary?
There is a strong, consistent positive correlation between educational attainment and average salary:

| Education Level | Employee Count | Average Salary ($) | Median Salary ($) |
| :--- | :---: | ---: | ---: |
| High School | 34 | $66,602.94 | $68,000.00 |
| Bachelor's | 154 | $81,834.42 | $81,000.00 |
| Master's | 162 | $99,135.80 | $100,000.00 |
| PhD | 70 | $120,064.29 | $122,750.00 |

Employees holding a **PhD** earn on average **80.3% more** than High School graduates (`+$53,461.34`) and **46.7% more** than Bachelor's degree holders (`+$38,229.87`).

### 2.7 What differences are observed between `RANK()` and `DENSE_RANK()`?
Because multiple employees share identical top salaries (e.g., two employees at `$152,000`, three at `$146,000`, two at `$138,000`), `RANK()` leaves gaps in the ranking sequence after ties, whereas `DENSE_RANK()` assigns consecutive integer ranks:

| Employee_ID | Employee_Name | Department | Salary ($) | `RANK()` | `DENSE_RANK()` | Observation |
| :--- | :--- | :--- | ---: | :---: | :---: | :--- |
| EMP1002 | Sanya Desai | Engineering | $152,000 | **1** | **1** | Tied for 1st |
| EMP1004 | Sanya Singh | Computer Science | $152,000 | **1** | **1** | Tied for 1st |
| EMP1005 | Ananya Kapoor | Computer Science | $146,000 | **3** | **2** | `RANK()` skips `2`; `DENSE_RANK()` stays consecutive (`2`) |
| EMP1014 | Vidya Reddy | Engineering | $146,000 | **3** | **2** | 3-way tie at `$146,000` |
| EMP1018 | Omkar Saxena | Engineering | $146,000 | **3** | **2** | 3-way tie at `$146,000` |
| EMP1029 | Sneha Sharma | Computer Science | $145,000 | **6** | **3** | `RANK()` skips `4, 5`; `DENSE_RANK()` assigns `3` |
| EMP1274 | Akash Chauhan | Engineering | $141,500 | **7** | **4** | Gap persists in `RANK()` |
| EMP1166 | Yash Tiwari | Engineering | $138,000 | **8** | **5** | Tied at `$138,000` |
| EMP1176 | Manish Iyer | Computer Science | $138,000 | **8** | **5** | Tied at `$138,000` |
| EMP1273 | Sameer Singh | Engineering | $137,500 | **10** | **6** | `RANK()` skips `9`; `DENSE_RANK()` assigns `6` |
