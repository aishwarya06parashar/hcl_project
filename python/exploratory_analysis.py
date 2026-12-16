"""
Exploratory Data Analysis and Visualization Script
Project: Salary and Hiring Trends by Department
Author: Aishwarya Parashar (ECE A)

Loads cleaned_hr_data.csv, computes descriptive statistics, salary bands,
hiring trends, manual department averages, RANK() vs DENSE_RANK() comparison,
and exports publication-quality charts to visualizations/generated_charts/.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns


def assign_salary_band(salary: float) -> str:
    """Group salary into clear HR compensation bands."""
    if salary < 60000:
        return "Under $60K"
    if salary < 80000:
        return "$60K - $79.9K"
    if salary < 100000:
        return "$80K - $99.9K"
    if salary < 120000:
        return "$100K - $119.9K"
    return "$120K+"


def run_eda(cleaned_path: Path, charts_dir: Path) -> None:
    charts_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="deep")
    plt.rcParams["figure.dpi"] = 150
    plt.rcParams["font.size"] = 10

    df = pd.read_csv(cleaned_path)
    df["Hire_Date"] = pd.to_datetime(df["Hire_Date"])
    df["Hire_Year"] = df["Hire_Date"].dt.year
    df["Hire_Month_Num"] = df["Hire_Date"].dt.month
    df["Hire_Month_Name"] = df["Hire_Date"].dt.strftime("%b")
    df["Salary_Band"] = df["Salary"].apply(assign_salary_band)

    print("=" * 72)
    print("OVERALL DATASET SUMMARY")
    print("=" * 72)
    print(f"Total Employees:      {len(df)}")
    print(f"Total Departments:    {df['Department'].nunique()}")
    print(f"Total Payroll:        ${df['Salary'].sum():,.2f}")
    print(f"Overall Avg Salary:   ${df['Salary'].mean():,.2f}")
    print(f"Median Salary:        ${df['Salary'].median():,.2f}")
    print(f"Minimum Salary:       ${df['Salary'].min():,.2f}")
    print(f"Maximum Salary:       ${df['Salary'].max():,.2f}")

    # ------------------------------------------------------------------
    # 1. Manual Department Salary Summary (for SQL Verification)
    # ------------------------------------------------------------------
    dept_summary = (
        df.groupby("Department", as_index=False)
        .agg(
            Employee_Count=("Employee_ID", "count"),
            Total_Salary=("Salary", "sum"),
            Avg_Salary=("Salary", "mean"),
            Min_Salary=("Salary", "min"),
            Max_Salary=("Salary", "max"),
        )
        .sort_values("Avg_Salary", ascending=False)
        .reset_index(drop=True)
    )
    print("\n" + "=" * 72)
    print("DEPARTMENT SUMMARY (MANUAL VERIFICATION REFERENCE)")
    print("=" * 72)
    print(dept_summary.to_string(index=False))

    # ------------------------------------------------------------------
    # 2. Education Level Summary
    # ------------------------------------------------------------------
    edu_order = ["High School", "Bachelor's", "Master's", "PhD"]
    edu_summary = (
        df.groupby("Education_Level", as_index=False)
        .agg(
            Employee_Count=("Employee_ID", "count"),
            Avg_Salary=("Salary", "mean"),
            Median_Salary=("Salary", "median"),
        )
    )
    edu_summary["Education_Level"] = pd.Categorical(
        edu_summary["Education_Level"], categories=edu_order, ordered=True
    )
    edu_summary = edu_summary.sort_values("Education_Level").reset_index(drop=True)
    print("\n" + "=" * 72)
    print("EDUCATION LEVEL SUMMARY")
    print("=" * 72)
    print(edu_summary.to_string(index=False))

    # ------------------------------------------------------------------
    # 3. Salary Band Summary
    # ------------------------------------------------------------------
    band_order = [
        "Under $60K",
        "$60K - $79.9K",
        "$80K - $99.9K",
        "$100K - $119.9K",
        "$120K+",
    ]
    band_summary = (
        df.groupby("Salary_Band", as_index=False)
        .agg(Employee_Count=("Employee_ID", "count"), Avg_Salary=("Salary", "mean"))
    )
    band_summary["Pct_Share"] = (band_summary["Employee_Count"] / len(df) * 100).round(2)
    band_summary["Salary_Band"] = pd.Categorical(
        band_summary["Salary_Band"], categories=band_order, ordered=True
    )
    band_summary = band_summary.sort_values("Salary_Band").reset_index(drop=True)
    print("\n" + "=" * 72)
    print("SALARY BAND SUMMARY")
    print("=" * 72)
    print(band_summary.to_string(index=False))

    # ------------------------------------------------------------------
    # 4. Hiring Trends (Monthly & Yearly)
    # ------------------------------------------------------------------
    monthly_hires = (
        df.groupby(["Hire_Month_Num", "Hire_Month_Name"], as_index=False)
        .agg(Hires=("Employee_ID", "count"))
        .sort_values("Hire_Month_Num")
        .reset_index(drop=True)
    )
    yearly_hires = (
        df.groupby("Hire_Year", as_index=False)
        .agg(Hires=("Employee_ID", "count"))
        .sort_values("Hire_Year")
        .reset_index(drop=True)
    )
    print("\n" + "=" * 72)
    print("MONTHLY HIRING COUNTS (ALL YEARS COMBINED)")
    print("=" * 72)
    print(monthly_hires.to_string(index=False))
    print("\nYEARLY HIRING COUNTS:")
    print(yearly_hires.to_string(index=False))

    # ------------------------------------------------------------------
    # 5. RANK() vs DENSE_RANK() Demonstration (Top 12)
    # ------------------------------------------------------------------
    ranked = df[["Employee_ID", "Employee_Name", "Department", "Salary"]].copy()
    ranked["SQL_RANK"] = ranked["Salary"].rank(method="min", ascending=False).astype(int)
    ranked["SQL_DENSE_RANK"] = ranked["Salary"].rank(method="dense", ascending=False).astype(int)
    ranked = ranked.sort_values(["Salary", "Employee_ID"], ascending=[False, True]).reset_index(drop=True)
    print("\n" + "=" * 72)
    print("TOP 12 EMPLOYEES: RANK() VS DENSE_RANK()")
    print("=" * 72)
    print(ranked.head(12).to_string(index=False))

    # ==================================================================
    # CHARTS GENERATION
    # ==================================================================

    # Chart 1: Average Salary by Department
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = sns.color_palette("Blues_d", n_colors=len(dept_summary))[::-1]
    bars = ax.barh(dept_summary["Department"], dept_summary["Avg_Salary"], color=colors)
    ax.invert_yaxis()
    ax.set_title("Average Employee Salary by Department", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Average Annual Salary ($)")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_xlim(0, dept_summary["Avg_Salary"].max() * 1.18)
    for bar in bars:
        width = bar.get_width()
        ax.text(
            width + 1500,
            bar.get_y() + bar.get_height() / 2,
            f"${width:,.0f}",
            va="center",
            fontsize=9.5,
            fontweight="bold",
        )
    plt.tight_layout()
    plt.savefig(charts_dir / "01_avg_salary_by_department.png")
    plt.close(fig)

    # Chart 2: Salary Distribution (Histogram + KDE)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(df["Salary"], bins=20, kde=True, color="#2b6cb0", edgecolor="white", ax=ax)
    mean_sal = df["Salary"].mean()
    med_sal = df["Salary"].median()
    ax.axvline(mean_sal, color="#e53e3e", linestyle="--", linewidth=2, label=f"Mean: ${mean_sal:,.0f}")
    ax.axvline(med_sal, color="#38a169", linestyle="-.", linewidth=2, label=f"Median: ${med_sal:,.0f}")
    ax.set_title("Overall Employee Salary Distribution", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Annual Salary ($)")
    ax.set_ylabel("Number of Employees")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "02_salary_distribution.png")
    plt.close(fig)

    # Chart 3: Employee Count by Department
    dept_counts = dept_summary.sort_values("Employee_Count", ascending=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(dept_counts["Department"], dept_counts["Employee_Count"], color="#3182ce", width=0.58)
    ax.set_title("Employee Headcount by Department", fontsize=13, fontweight="bold", pad=12)
    ax.set_ylabel("Number of Employees")
    ax.set_ylim(0, dept_counts["Employee_Count"].max() * 1.18)
    plt.xticks(rotation=20, ha="right")
    for bar in bars:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 1.5,
            f"{int(h)}",
            ha="center",
            fontsize=9.5,
            fontweight="bold",
        )
    plt.tight_layout()
    plt.savefig(charts_dir / "03_employee_count_by_department.png")
    plt.close(fig)

    # Chart 4: Hiring Trends by Month (Seasonal) & Year
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].plot(
        monthly_hires["Hire_Month_Name"],
        monthly_hires["Hires"],
        marker="o",
        linewidth=2.5,
        color="#2b6cb0",
    )
    axes[0].fill_between(
        range(len(monthly_hires)),
        monthly_hires["Hires"],
        alpha=0.15,
        color="#2b6cb0",
    )
    axes[0].set_title("Monthly Hiring Trends (Seasonal Pattern)", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Employees Hired")
    for x_i, y_i in enumerate(monthly_hires["Hires"]):
        axes[0].text(x_i, y_i + 1.2, str(y_i), ha="center", fontsize=8.5, fontweight="bold")
    axes[0].set_ylim(0, monthly_hires["Hires"].max() * 1.2)

    bars_yr = axes[1].bar(
        yearly_hires["Hire_Year"].astype(str),
        yearly_hires["Hires"],
        color="#319795",
        width=0.58,
    )
    axes[1].set_title("Annual Hiring Volume (2018 - 2026)", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Hire Year")
    axes[1].set_ylabel("Employees Hired")
    axes[1].set_ylim(0, yearly_hires["Hires"].max() * 1.2)
    for bar in bars_yr:
        h = bar.get_height()
        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            h + 1.0,
            f"{int(h)}",
            ha="center",
            fontsize=8.5,
            fontweight="bold",
        )
    plt.tight_layout()
    plt.savefig(charts_dir / "04_hiring_trends_by_month.png")
    plt.close(fig)

    # Chart 5: Education-Level Distribution & Average Salary
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    bars_edu_cnt = axes[0].bar(
        edu_summary["Education_Level"].astype(str),
        edu_summary["Employee_Count"],
        color=["#a0aec0", "#63b3ed", "#3182ce", "#2c5282"],
        width=0.55,
    )
    axes[0].set_title("Employee Count by Education Level", fontsize=12, fontweight="bold")
    axes[0].set_ylabel("Number of Employees")
    axes[0].set_ylim(0, edu_summary["Employee_Count"].max() * 1.18)
    for bar in bars_edu_cnt:
        h = bar.get_height()
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            h + 2,
            f"{int(h)}",
            ha="center",
            fontsize=9.5,
            fontweight="bold",
        )

    bars_edu_sal = axes[1].bar(
        edu_summary["Education_Level"].astype(str),
        edu_summary["Avg_Salary"],
        color=["#a0aec0", "#63b3ed", "#3182ce", "#2c5282"],
        width=0.55,
    )
    axes[1].set_title("Average Salary by Education Level", fontsize=12, fontweight="bold")
    axes[1].set_ylabel("Average Annual Salary ($)")
    axes[1].yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    axes[1].set_ylim(0, edu_summary["Avg_Salary"].max() * 1.18)
    for bar in bars_edu_sal:
        h = bar.get_height()
        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            h + 2000,
            f"${h:,.0f}",
            ha="center",
            fontsize=9,
            fontweight="bold",
        )
    plt.tight_layout()
    plt.savefig(charts_dir / "05_education_level_distribution.png")
    plt.close(fig)

    # Chart 6: Salary Bands Visualization
    fig, ax = plt.subplots(figsize=(9, 5))
    bars_band = ax.bar(
        band_summary["Salary_Band"].astype(str),
        band_summary["Employee_Count"],
        color=["#cbd5e0", "#90cdf4", "#4299e1", "#2b6cb0", "#1a365d"],
        width=0.58,
    )
    ax.set_title("Employee Distribution Across Salary Bands", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Salary Band")
    ax.set_ylabel("Number of Employees")
    ax.set_ylim(0, band_summary["Employee_Count"].max() * 1.2)
    for bar, pct in zip(bars_band, band_summary["Pct_Share"]):
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 2,
            f"{int(h)} ({pct:.1f}%)",
            ha="center",
            fontsize=9,
            fontweight="bold",
        )
    plt.tight_layout()
    plt.savefig(charts_dir / "06_salary_bands_distribution.png")
    plt.close(fig)

    # Chart 7: Salary Spread by Department (Boxplot)
    fig, ax = plt.subplots(figsize=(10, 5.5))
    order = dept_summary["Department"].tolist()
    sns.boxplot(
        data=df,
        x="Department",
        y="Salary",
        order=order,
        palette="Blues_r",
        hue="Department",
        legend=False,
        ax=ax,
    )
    ax.set_title("Salary Range and Spread by Department", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Department")
    ax.set_ylabel("Annual Salary ($)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    plt.xticks(rotation=18, ha="right")
    plt.tight_layout()
    plt.savefig(charts_dir / "07_salary_by_department_boxplot.png")
    plt.close(fig)

    print(f"\nSaved 7 charts to: {charts_dir}")


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    cleaned_csv = project_root / "dataset" / "cleaned_hr_data.csv"
    charts_output_dir = project_root / "visualizations" / "generated_charts"
    run_eda(cleaned_csv, charts_output_dir)
