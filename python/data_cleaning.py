"""
Data Cleaning and Validation Pipeline
Project: Salary and Hiring Trends by Department
Author: Aishwarya Parashar (ECE A)

This script loads raw_hr_data.csv, inspects data quality issues,
documents every cleaning action (no silent removals), validates types
and ranges, and exports cleaned_hr_data.csv for Oracle SQL and Power BI.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def standardize_department(dept_series: pd.Series) -> tuple[pd.Series, int]:
    """Standardize department names by trimming whitespace and mapping variants."""
    mapping = {
        "hr": "Human Resources",
        "h.r.": "Human Resources",
        "human resource": "Human Resources",
        "human resources": "Human Resources",
        "comp sci": "Computer Science",
        "cs": "Computer Science",
        "comp. science": "Computer Science",
        "computer science": "Computer Science",
        "eng": "Engineering",
        "engg": "Engineering",
        "engineering": "Engineering",
        "fin": "Finance",
        "finance": "Finance",
        "acad affairs": "Academic Affairs",
        "academic affair": "Academic Affairs",
        "academic affairs": "Academic Affairs",
        "student serv": "Student Services",
        "student service": "Student Services",
        "student services": "Student Services",
    }

    original = dept_series.astype(str)
    cleaned = original.str.strip().str.lower().map(mapping).fillna(original.str.strip())
    changed_count = int((original != cleaned).sum())
    return cleaned, changed_count


def clean_salary_strings(sal_series: pd.Series) -> tuple[pd.Series, int]:
    """Strip currency symbols/commas and convert Salary column to numeric."""
    as_str = sal_series.astype(str)
    formatted_mask = sal_series.notna() & as_str.str.contains(r"[\$,]", regex=True)
    formatted_count = int(formatted_mask.sum())

    numeric_sal = (
        sal_series.astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    numeric_sal = pd.to_numeric(numeric_sal, errors="coerce")
    return numeric_sal, formatted_count


def clean_hr_data(raw_path: Path, cleaned_path: Path) -> pd.DataFrame:
    print("=" * 70)
    print("STEP 1: LOADING RAW DATASET")
    print("=" * 70)
    df = pd.read_csv(raw_path)
    initial_rows = len(df)
    print(f"Raw dataset shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nColumn data types (raw):")
    print(df.dtypes)

    print("\n" + "=" * 70)
    print("STEP 2: INITIAL MISSING-VALUE INSPECTION")
    print("=" * 70)
    missing_before = df.isnull().sum()
    print(missing_before[missing_before > 0])

    # Trim whitespace from text columns
    text_cols = [
        "Employee_ID", "Employee_Name", "Department",
        "Job_Title", "Education_Level", "Employment_Status",
    ]
    for col in text_cols:
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()

    print("\n" + "=" * 70)
    print("STEP 3: DEPARTMENT NAME STANDARDIZATION")
    print("=" * 70)
    df["Department"], dept_changes = standardize_department(df["Department"])
    print(f"Standardized {dept_changes} non-standard department entries.")
    print("Unique standardized departments:", sorted(df["Department"].unique()))

    print("\n" + "=" * 70)
    print("STEP 4: DATA TYPE CORRECTION (SALARY & HIRE_DATE)")
    print("=" * 70)
    df["Salary"], sal_fmt_fixed = clean_salary_strings(df["Salary"])
    print(f"Cleaned currency/comma formatting on {sal_fmt_fixed} Salary values.")

    # Parse mixed Hire_Date formats (e.g., YYYY-MM-DD, YYYY/MM/DD, DD-MM-YYYY)
    raw_dates = df["Hire_Date"].astype(str).str.strip()
    iso_slash_mask = raw_dates.str.match(r"^\d{4}[/-]\d{2}[/-]\d{2}$")
    dmy_mask = raw_dates.str.match(r"^\d{2}-\d{2}-\d{4}$")
    mixed_date_count = int((~raw_dates.str.match(r"^\d{4}-\d{2}-\d{2}$")).sum())

    parsed_dates = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    parsed_dates.loc[iso_slash_mask] = pd.to_datetime(
        raw_dates.loc[iso_slash_mask], format="mixed"
    )
    parsed_dates.loc[dmy_mask] = pd.to_datetime(
        raw_dates.loc[dmy_mask], format="%d-%m-%Y"
    )
    # Fallback for any remaining date strings
    remaining_mask = parsed_dates.isna() & raw_dates.notna()
    if remaining_mask.any():
        parsed_dates.loc[remaining_mask] = pd.to_datetime(
            raw_dates.loc[remaining_mask], format="mixed"
        )
    df["Hire_Date"] = parsed_dates
    print(f"Standardized {mixed_date_count} non-ISO Hire_Date values to YYYY-MM-DD.")

    print("\n" + "=" * 70)
    print("STEP 5: DUPLICATE EMPLOYEE_ID DETECTION & HANDLING")
    print("=" * 70)
    exact_dups = df[df.duplicated(keep="first")]
    print(f"Exact duplicate rows detected: {len(exact_dups)}")
    if not exact_dups.empty:
        print("  Exact duplicate Employee_IDs:", sorted(exact_dups["Employee_ID"].tolist()))

    # Remove exact duplicates first
    df = df.drop_duplicates(keep="first").reset_index(drop=True)

    # Now detect remaining duplicate Employee_IDs with conflicting attributes
    id_dups = df[df.duplicated(subset=["Employee_ID"], keep=False)].sort_values("Employee_ID")
    conflicting_ids = sorted(id_dups["Employee_ID"].unique().tolist())
    print(f"Conflicting duplicate Employee_ID groups detected: {len(conflicting_ids)}")
    if conflicting_ids:
        print("  Conflicting Employee_IDs:", conflicting_ids)
        # Keep the primary canonical record (prefer valid non-temporary titles)
        df["_is_temp"] = df["Job_Title"].isin(["Temp Specialist", "Associate Analyst", "Coordinator"])
        df = (
            df.sort_values(by=["Employee_ID", "_is_temp"], ascending=[True, True])
            .drop_duplicates(subset=["Employee_ID"], keep="first")
            .drop(columns=["_is_temp"])
            .reset_index(drop=True)
        )
    dup_removed = initial_rows - len(df)
    print(f"Total duplicate records removed: {dup_removed}")

    print("\n" + "=" * 70)
    print("STEP 6: FUTURE HIRE DATE DETECTION & REMOVAL")
    print("=" * 70)
    reference_date = pd.Timestamp.today().normalize()
    future_mask = df["Hire_Date"] > reference_date
    future_records = df[future_mask]
    print(f"Reference cutoff date: {reference_date.strftime('%Y-%m-%d')}")
    print(f"Future hire date records found: {len(future_records)}")
    if not future_records.empty:
        for _, row in future_records.iterrows():
            print(
                f"  Removed {row['Employee_ID']} ({row['Employee_Name']}) - "
                f"Hire_Date={row['Hire_Date'].strftime('%Y-%m-%d')}"
            )
    df = df[~future_mask].reset_index(drop=True)

    print("\n" + "=" * 70)
    print("STEP 7: SALARY VALIDATION (NEGATIVE, ZERO, EXTREME OUTLIERS)")
    print("=" * 70)
    # Valid realistic salary bounds for HR/Education staff: $15,000 to $500,000
    invalid_sal_mask = df["Salary"].notna() & ((df["Salary"] <= 0) | (df["Salary"] > 500000))
    invalid_sal_records = df[invalid_sal_mask]
    print(f"Invalid salary records found: {len(invalid_sal_records)}")
    if not invalid_sal_records.empty:
        for _, row in invalid_sal_records.iterrows():
            print(
                f"  Removed {row['Employee_ID']} ({row['Employee_Name']}) - "
                f"Salary={row['Salary']}"
            )
    df = df[~invalid_sal_mask].reset_index(drop=True)

    print("\n" + "=" * 70)
    print("STEP 8: MISSING VALUE IMPUTATION")
    print("=" * 70)
    # 1. Education_Level: impute with Department mode
    edu_missing = int(df["Education_Level"].isna().sum())
    if edu_missing > 0:
        dept_edu_mode = df.groupby("Department")["Education_Level"].transform(
            lambda s: s.mode().iloc[0] if not s.mode().empty else "Bachelor's"
        )
        df["Education_Level"] = df["Education_Level"].fillna(dept_edu_mode)
    print(f"Imputed missing Education_Level values (Department mode): {edu_missing}")

    # 2. Employment_Status: impute with overall mode
    status_missing = int(df["Employment_Status"].isna().sum())
    if status_missing > 0:
        df["Employment_Status"] = df["Employment_Status"].fillna(
            df["Employment_Status"].mode().iloc[0]
        )
    print(f"Imputed missing Employment_Status values (overall mode): {status_missing}")

    # 3. Experience_Years: impute with Department median
    exp_missing = int(df["Experience_Years"].isna().sum())
    if exp_missing > 0:
        dept_exp_med = df.groupby("Department")["Experience_Years"].transform("median")
        df["Experience_Years"] = df["Experience_Years"].fillna(dept_exp_med)
    df["Experience_Years"] = df["Experience_Years"].round(0).astype(int)
    print(f"Imputed missing Experience_Years values (Department median): {exp_missing}")

    # 4. Salary: impute with Department + Education_Level median (rounded to 500)
    sal_missing = int(df["Salary"].isna().sum())
    if sal_missing > 0:
        grp_sal_med = df.groupby(["Department", "Education_Level"])["Salary"].transform("median")
        dept_sal_med = df.groupby("Department")["Salary"].transform("median")
        imputed_sal = grp_sal_med.fillna(dept_sal_med)
        df["Salary"] = df["Salary"].fillna((imputed_sal / 500).round() * 500)
    df["Salary"] = df["Salary"].round(2)
    print(f"Imputed missing Salary values (Dept + Education median): {sal_missing}")

    # Sort cleanly by Employee_ID and format Hire_Date as YYYY-MM-DD string for CSV export
    df = df.sort_values("Employee_ID").reset_index(drop=True)
    df["Hire_Date"] = df["Hire_Date"].dt.strftime("%Y-%m-%d")

    print("\n" + "=" * 70)
    print("STEP 9: FINAL VALIDATION & EXPORT")
    print("=" * 70)
    print("Remaining missing values:", int(df.isnull().sum().sum()))
    print("Unique Employee_IDs:", df["Employee_ID"].nunique())
    print(f"Records before cleaning: {initial_rows}")
    print(f"Records removed:         {initial_rows - len(df)}")
    print(f"Records after cleaning:  {len(df)}")

    cleaned_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(cleaned_path, index=False)
    print(f"Saved cleaned dataset to: {cleaned_path}")
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_csv = project_root / "dataset" / "raw_hr_data.csv"
    cleaned_csv = project_root / "dataset" / "cleaned_hr_data.csv"
    clean_hr_data(raw_csv, cleaned_csv)
