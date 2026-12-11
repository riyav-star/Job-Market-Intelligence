"""Save the exploratory figures to reports/figures."""
import matplotlib
import numpy as np
from scipy.stats import kruskal

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from database import ROOT, execute_query, load_postings
from feature_engineering import prepare_modeling_data

FIGURES = ROOT / "reports" / "figures"


def save(name, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(FIGURES / name, dpi=200)
    plt.close()


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    everything = load_postings()
    df, _ = prepare_modeling_data(everything)

    salary = df["annual_salary"].astype(float)
    stats_table = salary.describe()
    stats_table["skewness"] = salary.skew()
    stats_table["log_skewness"] = np.log(salary).skew()
    groups = [g.astype(float) for level, g in df.groupby("experience_level")["annual_salary"]
              if level != "unknown"]
    test = kruskal(*groups)
    stats_table["kruskal_H_experience"] = test.statistic
    stats_table["kruskal_p_experience"] = test.pvalue
    # Effect size (epsilon squared): share of rank variation explained by level.
    n = sum(len(g) for g in groups)
    stats_table["epsilon_squared_experience"] = test.statistic / (n - 1)
    stats_table.rename("value").to_csv(ROOT / "reports" / "salary_statistics.csv")

    plt.figure(figsize=(6, 4.2))
    plt.hist(df.loc[df["annual_salary"] <= df["annual_salary"].quantile(0.99),
                    "annual_salary"].astype(float) / 1000, bins=40)
    save("salary_distribution.png", "Salary Distribution (Up to 99th Percentile)",
         "Annual Salary (USD, Thousands)", "Number of Postings")

    plt.figure(figsize=(6, 4.2))
    order = df.groupby("experience_level")["annual_salary"].median().sort_values()
    plt.barh(order.index, order.astype(float) / 1000)
    save("salary_by_experience.png", "Median Salary by Experience Level",
         "Median Annual Salary (USD, Thousands)", "Experience Level")

    plt.figure(figsize=(6, 4.2))
    missing = (everything.replace("", None).isna().mean() * 100).sort_values()
    plt.barh(missing.index, missing)
    save("missing_values.png", "Missing Values by Column", "Missing Values (%)", "Column")

    queries = {
        "top_job_titles.png": ("Most Common Job Titles", "Job Title", """
            SELECT LOWER(TRIM(job_title)) AS label, COUNT(*) AS n FROM postings
            GROUP BY 1 ORDER BY n DESC LIMIT 10"""),
        "top_companies.png": ("Companies With the Most Postings", "Company", """
            SELECT c.standardized_name AS label, COUNT(*) AS n FROM postings p
            JOIN companies c USING (company_id) GROUP BY 1 ORDER BY n DESC LIMIT 10"""),
        "top_skills.png": ("Most Requested Skills", "Skill", """
            SELECT s.standardized_skill AS label, COUNT(DISTINCT ps.posting_id) AS n
            FROM posting_skills ps JOIN skills s USING (skill_id)
            GROUP BY 1 ORDER BY n DESC LIMIT 15"""),
    }
    for filename, (title, ylabel, query) in queries.items():
        table = execute_query(query).iloc[::-1]
        plt.figure(figsize=(6, 4.5))
        plt.barh(table["label"], table["n"])
        save(filename, title, "Number of Postings", ylabel)

    pairs = df.assign(skill=df["std_skills"].str.split(";")).explode("skill")
    stats = pairs[pairs["skill"] != ""].groupby("skill")["annual_salary"].agg(["count", "median"])
    stats = stats[stats["count"] >= 20].sort_values("median").tail(15)
    if len(stats):
        plt.figure(figsize=(6, 4.5))
        plt.barh(stats.index, stats["median"].astype(float) / 1000)
        save("salary_by_skill.png", "Median Salary by Skill (20+ Postings)",
             "Median Annual Salary (USD, Thousands)", "Skill")

    print(f"Figures saved to {FIGURES}")


if __name__ == "__main__":
    main()
