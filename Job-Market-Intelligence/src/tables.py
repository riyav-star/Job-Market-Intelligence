"""Write the result CSVs to reports/tables.md with titles and readable headings."""
from pathlib import Path

import pandas as pd

REPORTS = Path(__file__).resolve().parents[1] / "reports"

TABLES = {
    "salary_statistics": "Salary Statistics",
    "model_comparison": "Model Comparison by Data Version (Average Across Splits)",
    "results_by_seed": "Model Results by Random Seed",
    "feature_ablation": "Feature Ablation (XGBoost)",
    "errors_by_salary_band": "Random Forest Errors by Salary Band",
    "errors_by_experience_level": "Random Forest Errors by Experience Level",
    "query_results/salary_by_experience": "Salary Percentiles by Experience Level",
    "query_results/skill_salary_premium": "Salary Premium by Skill",
    "query_results/top_skill_pairs": "Most Common Skill Pairs",
    "query_results/top_paying_companies_per_level": "Top-Paying Companies by Experience Level",
    "query_results/duplicate_candidates": "Duplicate Posting Candidates",
    "query_results/company_name_variants": "Company Name Variants",
}

HEADINGS = {
    "Unnamed: 0": "Statistic", "value": "Value", "version": "Data Version",
    "model": "Model", "seed": "Random Seed", "removed": "Feature Removed",
    "MAE": "Mean Absolute Error (USD)", "RMSE": "Root Mean Squared Error (USD)",
    "R2": "R²", "mean_error": "Mean Error (USD)", "salary_band": "Salary Band",
    "experience_level": "Experience Level", "postings": "Number of Postings",
    "p25": "25th Percentile (USD)", "median": "Median (USD)", "p75": "75th Percentile (USD)",
    "skill": "Skill", "median_salary": "Median Salary (USD)",
    "premium_over_overall": "Premium Over Overall Median (USD)",
    "skill_1": "First Skill", "skill_2": "Second Skill", "rank": "Rank",
    "company": "Company", "average_salary": "Average Salary (USD)", "title": "Job Title",
    "location": "Location", "copies": "Copies", "standardized_name": "Standardized Name",
    "variants": "Number of Variants", "original_names": "Original Names",
}

LABELS = {
    "count": "Number of Postings", "mean": "Mean (USD)", "std": "Standard Deviation (USD)",
    "min": "Minimum (USD)", "25%": "25th Percentile (USD)", "50%": "Median (USD)",
    "75%": "75th Percentile (USD)", "max": "Maximum (USD)", "skewness": "Skewness",
    "log_skewness": "Skewness of Log Salary",
    "kruskal_H_experience": "Kruskal-Wallis H (Experience Level)",
    "kruskal_p_experience": "Kruskal-Wallis p-Value (Experience Level)",
    "epsilon_squared_experience": "Epsilon Squared (Experience Level)",
    "none": "None", "job_title": "Job Title", "location": "Location",
    "experience_level": "Experience Level", "company": "Company", "skills": "Skills",
}

WHOLE = {"seed", "postings", "rank", "copies", "variants"}


def cell(column, value, row_label):
    if pd.isna(value):
        return ""
    if column in ("Unnamed: 0", "removed"):
        return LABELS.get(value, value)
    if isinstance(value, str):
        return value.replace("|", "\\|")
    if column == "R2":
        return f"{value:.4f}"
    if column in WHOLE or row_label == "count":
        return f"{value:,.0f}"
    if row_label and ("skew" in row_label or "kruskal" in row_label or "epsilon" in row_label):
        if row_label == "kruskal_p_experience" and value < 0.001:
            return "< 0.001"
        if row_label == "kruskal_H_experience":
            return f"{value:,.0f}"
        return f"{value:.3f}"
    return f"{value:,.0f}"


def main():
    lines = ["# Result Tables", ""]
    for number, (name, title) in enumerate(TABLES.items(), 1):
        table = pd.read_csv(REPORTS / f"{name}.csv")
        lines += [f"## Table {number}. {title}", "",
                  "| " + " | ".join(HEADINGS.get(c, c) for c in table.columns) + " |",
                  "|" + " --- |" * len(table.columns)]
        for row in table.to_dict("records"):
            label = row.get("Unnamed: 0")
            lines.append("| " + " | ".join(cell(c, row[c], label) for c in table.columns) + " |")
        lines.append("")
    (REPORTS / "tables.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Tables saved to {REPORTS / 'tables.md'}")


if __name__ == "__main__":
    main()
