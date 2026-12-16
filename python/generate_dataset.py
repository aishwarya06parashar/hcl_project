"""
Dataset Generator for 'Salary and Hiring Trends by Department'
Generates a realistic HR and Education dataset (437 raw records) with
intentional data-quality issues for demonstration of Python cleaning.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_raw_hr_dataset(output_path: Path, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    # Department configurations: (base_salary, weight, job_titles)
    departments = {
        "Computer Science": {
            "base": 88000,
            "weight": 0.21,
            "titles": [
                "Assistant Professor",
                "Associate Professor",
                "Professor",
                "Research Scientist",
                "Lab Instructor",
                "Systems Lecturer",
            ],
        },
        "Engineering": {
            "base": 92000,
            "weight": 0.19,
            "titles": [
                "Engineering Lecturer",
                "Senior Engineer",
                "Research Engineer",
                "Lab Manager",
                "Associate Professor",
                "Project Lead",
            ],
        },
        "Finance": {
            "base": 76000,
            "weight": 0.15,
            "titles": [
                "Financial Analyst",
                "Senior Accountant",
                "Budget Specialist",
                "Payroll Coordinator",
                "Finance Manager",
            ],
        },
        "Human Resources": {
            "base": 68000,
            "weight": 0.14,
            "titles": [
                "HR Specialist",
                "Talent Acquisition Partner",
                "HR Generalist",
                "Compensation Analyst",
                "HR Manager",
            ],
        },
        "Academic Affairs": {
            "base": 71000,
            "weight": 0.16,
            "titles": [
                "Academic Advisor",
                "Curriculum Specialist",
                "Program Coordinator",
                "Registrar Officer",
                "Director of Curriculum",
            ],
        },
        "Student Services": {
            "base": 56000,
            "weight": 0.15,
            "titles": [
                "Admissions Counselor",
                "Student Support Specialist",
                "Career Advisor",
                "Enrollment Coordinator",
                "Student Affairs Lead",
            ],
        },
    }

    first_names = [
        "Aarav", "Aditi", "Akash", "Ananya", "Arjun", "Bhavna", "Chirag", "Deepak",
        "Divya", "Esha", "Farhan", "Gaurav", "Harsh", "Isha", "Jatin", "Kavya",
        "Kiran", "Lakshmi", "Manish", "Meera", "Nikhil", "Nisha", "Omkar", "Pooja",
        "Pranav", "Priya", "Rahul", "Rhea", "Rohan", "Sakshi", "Sameer", "Sanya",
        "Siddharth", "Sneha", "Tanvi", "Varun", "Vidya", "Vikram", "Yash", "Zoya",
    ]
    last_names = [
        "Sharma", "Verma", "Patel", "Gupta", "Mehta", "Nair", "Iyer", "Rao",
        "Singh", "Kulkarni", "Joshi", "Kapoor", "Malhotra", "Bhat", "Das", "Bose",
        "Reddy", "Chauhan", "Tiwari", "Saxena", "Desai", "Menon", "Agarwal", "Sinha",
    ]

    education_levels = ["High School", "Bachelor's", "Master's", "PhD"]
    edu_probs_by_dept = {
        "Computer Science": [0.03, 0.25, 0.42, 0.30],
        "Engineering": [0.04, 0.30, 0.41, 0.25],
        "Finance": [0.06, 0.48, 0.40, 0.06],
        "Human Resources": [0.08, 0.50, 0.37, 0.05],
        "Academic Affairs": [0.05, 0.35, 0.45, 0.15],
        "Student Services": [0.15, 0.55, 0.27, 0.03],
    }
    edu_bonus = {
        "High School": -12000,
        "Bachelor's": 0,
        "Master's": 14000,
        "PhD": 28000,
    }

    employment_statuses = ["Full-Time", "Part-Time", "Contract"]
    status_probs = [0.78, 0.12, 0.10]
    status_factor = {"Full-Time": 1.0, "Part-Time": 0.68, "Contract": 0.90}

    # Month weights to create realistic academic/corporate hiring peaks (Jul-Sep)
    month_weights = np.array([
        0.07, 0.06, 0.08, 0.07, 0.06, 0.08,
        0.11, 0.15, 0.13, 0.08, 0.06, 0.05,
    ])
    month_weights = month_weights / month_weights.sum()

    years = np.arange(2018, 2027)
    year_weights = np.array([0.07, 0.09, 0.08, 0.11, 0.14, 0.14, 0.13, 0.13, 0.11])
    year_weights = year_weights / year_weights.sum()

    dept_names = list(departments.keys())
    dept_probs = [departments[d]["weight"] for d in dept_names]

    n_base = 420
    records = []

    for i in range(n_base):
        emp_id = f"EMP{1001 + i}"
        name = f"{rng.choice(first_names)} {rng.choice(last_names)}"
        dept = str(rng.choice(dept_names, p=dept_probs))
        title = str(rng.choice(departments[dept]["titles"]))
        edu = str(rng.choice(education_levels, p=edu_probs_by_dept[dept]))
        status = str(rng.choice(employment_statuses, p=status_probs))

        hire_year = int(rng.choice(years, p=year_weights))
        hire_month = int(rng.choice(np.arange(1, 13), p=month_weights))
        # Ensure all valid 2026 hires are on or before Nov 30, 2026
        if hire_year == 2026 and hire_month == 12:
            hire_month = 8
        max_day = 28 if hire_month == 2 else (30 if hire_month in [4, 6, 9, 11] else 31)
        hire_day = int(rng.integers(1, max_day + 1))
        hire_date = f"{hire_year:04d}-{hire_month:02d}-{hire_day:02d}"

        # Experience years correlated with tenure and education
        tenure = max(0, 2026 - hire_year)
        exp_years = int(np.clip(tenure + rng.integers(0, 11), 0, 28))

        base_sal = departments[dept]["base"]
        raw_sal = (
            base_sal
            + edu_bonus[edu]
            + exp_years * 1450
            + rng.normal(0, 4500)
        ) * status_factor[status]
        # Round to nearest 500 to naturally introduce realistic salary ties
        salary = int(np.clip(round(raw_sal / 500) * 500, 32000, 155000))

        records.append({
            "Employee_ID": emp_id,
            "Employee_Name": name,
            "Department": dept,
            "Job_Title": title,
            "Education_Level": edu,
            "Salary": salary,
            "Hire_Date": hire_date,
            "Employment_Status": status,
            "Experience_Years": exp_years,
        })

    df = pd.DataFrame(records)

    # Inject explicit top-rank and mid-rank salary ties so RANK() vs DENSE_RANK() is clear
    # Ensure top ranks have exact ties in Engineering / Computer Science
    top_indices = df[df["Department"].isin(["Engineering", "Computer Science"])].index[:5]
    df.loc[top_indices[0], "Salary"] = 152000
    df.loc[top_indices[1], "Salary"] = 152000
    df.loc[top_indices[2], "Salary"] = 146000
    df.loc[top_indices[3], "Salary"] = 146000
    df.loc[top_indices[4], "Salary"] = 146000

    # --- Intentional Data Quality Defects ---

    # 1. Inconsistent department names & whitespace padding (20 rows)
    dept_typos = {
        "Human Resources": ["hr", "H.R.", "Human Resource", "  human resources  "],
        "Computer Science": ["Comp Sci", "CS", "computer science ", "Comp. Science"],
        "Engineering": ["Eng", "engineering", "ENGG", " Engineering "],
        "Finance": ["Fin", "finance", "FINANCE"],
        "Academic Affairs": ["Acad Affairs", "academic affairs", "Academic Affair"],
        "Student Services": ["Student Serv", "student services", "Student Service"],
    }
    typo_candidates = df.sample(n=20, random_state=seed + 1).index
    for idx in typo_candidates:
        canonical = df.loc[idx, "Department"]
        df.loc[idx, "Department"] = str(rng.choice(dept_typos[canonical]))

    # 2. Mixed date formats in Hire_Date (8 rows)
    date_format_indices = df.sample(n=8, random_state=seed + 2).index
    for k, idx in enumerate(date_format_indices):
        dt = pd.to_datetime(df.loc[idx, "Hire_Date"])
        if k % 2 == 0:
            df.loc[idx, "Hire_Date"] = dt.strftime("%Y/%m/%d")
        else:
            df.loc[idx, "Hire_Date"] = dt.strftime("%d-%m-%Y")

    # 3. Missing values (15 rows total across different columns, non-overlapping)
    available_indices = df.index.difference(top_indices)
    missing_pool = pd.Series(available_indices).sample(n=15, random_state=seed + 3).tolist()
    for idx in missing_pool[0:5]:
        df.loc[idx, "Salary"] = np.nan
    for idx in missing_pool[5:9]:
        df.loc[idx, "Experience_Years"] = np.nan
    for idx in missing_pool[9:13]:
        df.loc[idx, "Education_Level"] = np.nan
    for idx in missing_pool[13:15]:
        df.loc[idx, "Employment_Status"] = np.nan

    # 4. Salary string formatting issues ($ and commas) on 6 non-NaN rows
    df["Salary"] = df["Salary"].astype("object")
    valid_sal_idx = df[df["Salary"].notna()].index.difference(top_indices)
    fmt_indices = pd.Series(valid_sal_idx).sample(n=6, random_state=seed + 4).tolist()
    for k, idx in enumerate(fmt_indices):
        val = int(float(df.loc[idx, "Salary"]))
        df.loc[idx, "Salary"] = f"${val:,}" if k % 2 == 0 else f"{val:,}"

    # 5. Duplicate Employee_ID records (5 exact duplicates + 3 conflicting duplicates = 8 rows)
    exact_dup_rows = df.loc[df["Salary"].notna()].iloc[10:15].copy()
    conflict_dup_rows = df.loc[df["Salary"].notna()].iloc[20:23].copy()
    conflict_dup_rows["Salary"] = [61500, 74500, 83500]
    conflict_dup_rows["Job_Title"] = ["Temp Specialist", "Associate Analyst", "Coordinator"]

    # 6. Future hire dates (5 rows in 2028-2029)
    future_rows = pd.DataFrame([
        {
            "Employee_ID": "EMP1421", "Employee_Name": "Aryan Verma",
            "Department": "Engineering", "Job_Title": "Research Engineer",
            "Education_Level": "Master's", "Salary": 94000,
            "Hire_Date": "2028-03-15", "Employment_Status": "Full-Time",
            "Experience_Years": 4,
        },
        {
            "Employee_ID": "EMP1422", "Employee_Name": "Meera Nair",
            "Department": "Computer Science", "Job_Title": "Assistant Professor",
            "Education_Level": "PhD", "Salary": 108000,
            "Hire_Date": "2028-07-01", "Employment_Status": "Full-Time",
            "Experience_Years": 6,
        },
        {
            "Employee_ID": "EMP1423", "Employee_Name": "Kabir Joshi",
            "Department": "Finance", "Job_Title": "Financial Analyst",
            "Education_Level": "Bachelor's", "Salary": 72000,
            "Hire_Date": "2028-11-20", "Employment_Status": "Full-Time",
            "Experience_Years": 3,
        },
        {
            "Employee_ID": "EMP1424", "Employee_Name": "Nisha Kapoor",
            "Department": "Human Resources", "Job_Title": "HR Generalist",
            "Education_Level": "Master's", "Salary": 76000,
            "Hire_Date": "2029-01-10", "Employment_Status": "Full-Time",
            "Experience_Years": 5,
        },
        {
            "Employee_ID": "EMP1425", "Employee_Name": "Rohan Patel",
            "Department": "Student Services", "Job_Title": "Admissions Counselor",
            "Education_Level": "Bachelor's", "Salary": 58000,
            "Hire_Date": "2029-05-05", "Employment_Status": "Contract",
            "Experience_Years": 2,
        },
    ])

    # 7. Invalid salary values (4 rows: 2 negative, 1 zero, 1 extreme typo outlier)
    invalid_salary_rows = pd.DataFrame([
        {
            "Employee_ID": "EMP1426", "Employee_Name": "Sanya Gupta",
            "Department": "Finance", "Job_Title": "Payroll Coordinator",
            "Education_Level": "Bachelor's", "Salary": -48000,
            "Hire_Date": "2023-06-12", "Employment_Status": "Full-Time",
            "Experience_Years": 4,
        },
        {
            "Employee_ID": "EMP1427", "Employee_Name": "Vikram Rao",
            "Department": "Engineering", "Job_Title": "Senior Engineer",
            "Education_Level": "Master's", "Salary": -65000,
            "Hire_Date": "2022-09-18", "Employment_Status": "Full-Time",
            "Experience_Years": 7,
        },
        {
            "Employee_ID": "EMP1428", "Employee_Name": "Divya Menon",
            "Department": "Academic Affairs", "Job_Title": "Academic Advisor",
            "Education_Level": "Master's", "Salary": 0,
            "Hire_Date": "2024-02-14", "Employment_Status": "Full-Time",
            "Experience_Years": 3,
        },
        {
            "Employee_ID": "EMP1429", "Employee_Name": "Deepak Sharma",
            "Department": "Computer Science", "Job_Title": "Lab Instructor",
            "Education_Level": "Bachelor's", "Salary": 9500000,
            "Hire_Date": "2021-08-25", "Employment_Status": "Full-Time",
            "Experience_Years": 5,
        },
    ])

    raw_df = pd.concat(
        [df, exact_dup_rows, conflict_dup_rows, future_rows, invalid_salary_rows],
        ignore_index=True,
    )

    # Shuffle rows realistically while keeping reproducible order
    raw_df = raw_df.sample(frac=1.0, random_state=seed + 10).reset_index(drop=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    raw_df.to_csv(output_path, index=False)
    print(f"Generated raw dataset with {len(raw_df)} rows at: {output_path}")
    return raw_df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_path = project_root / "dataset" / "raw_hr_data.csv"
    generate_raw_hr_dataset(raw_path)
