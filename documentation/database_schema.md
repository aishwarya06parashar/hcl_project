# Database Schema & Star Schema Design

**Project:** Salary and Hiring Trends by Department  
**Student:** Aishwarya Parashar (Class: ECE A)  
**Target RDBMS:** Oracle SQL (19c / 21c / XE)

---

## 1. Schema Overview

The Oracle SQL implementation ([01_create_tables.sql](../sql/01_create_tables.sql)) supports both:
1. **Operational Staging Table (`EMPLOYEES`):** Directly receives the `420` validated rows from `dataset/cleaned_hr_data.csv` with primary key and `CHECK` constraints.
2. **Analytical Star Schema (`FACT_EMPLOYEE` + 3 Dimensions):** Normalizes department, education, and calendar attributes for fast analytical slicing in Oracle SQL and Power BI.

---

## 2. Star Schema ER Diagram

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

---

## 3. Table Descriptions & Relationships

| Table Name | Role | Primary Key | Foreign Keys / Constraints | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **`EMPLOYEES`** | Operational Table | `Employee_ID` | `CHECK (Salary > 0 AND Salary <= 500000)`, `CHECK (Experience_Years >= 0)`, `CHECK (Education_Level IN ...)`, `CHECK (Employment_Status IN ...)` | Stores cleaned employee records loaded directly from CSV. Used by analytical views and queries. |
| **`FACT_EMPLOYEE`** | Fact Table | `Employee_ID` | `Department_Key -> DIM_DEPARTMENT`, `Education_Key -> DIM_EDUCATION`, `Date_Key -> DIM_DATE` | Central analytical table storing compensation (`Salary`), tenure (`Experience_Years`), and foreign keys to dimensions. |
| **`DIM_DEPARTMENT`** | Dimension Table | `Department_Key` | `UNIQUE (Department_Name)` | Stores standardized department names (`6` rows) for grouping and department-level KPIs. |
| **`DIM_EDUCATION`** | Dimension Table | `Education_Key` | `UNIQUE (Education_Level)` | Stores education categories (`4` rows) along with `Education_Rank` (`1` to `4`) for proper ordinal sorting. |
| **`DIM_DATE`** | Dimension Table | `Date_Key` (`YYYYMMDD`) | `UNIQUE (Full_Date)` | Enables year, quarter, and month drill-down for hiring trend analysis. |

---

## 4. Relationship Cardinality

- **`DIM_DEPARTMENT (1)` -> `FACT_EMPLOYEE (Many)`**: One department employs many employees.
- **`DIM_EDUCATION (1)` -> `FACT_EMPLOYEE (Many)`**: One education level applies to many employees.
- **`DIM_DATE (1)` -> `FACT_EMPLOYEE (Many)`**: Multiple employees can share the same hire date.
