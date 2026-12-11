"""Load data/raw/postings.csv into PostgreSQL."""
import pandas as pd
from sqlalchemy import text

from database import ROOT, get_engine
from preprocessing import annualize_salaries, extract_skills, standardize_company

COLUMNS = [
    "job_id", "company_name", "title", "description", "skills_desc", "location",
    "formatted_experience_level", "min_salary", "med_salary", "max_salary",
    "currency", "pay_period",
]


def main():
    path = ROOT / "data" / "raw" / "postings.csv"
    if not path.exists() or path.stat().st_size == 0:
        raise SystemExit(f"{path} is missing or empty. Download it from Kaggle first.")

    print("Reading postings.csv ...")
    raw = pd.read_csv(path, usecols=COLUMNS, low_memory=False)
    raw = raw.drop_duplicates(subset="job_id").reset_index(drop=True)

    raw["company_name"] = raw["company_name"].astype("string").str.strip().replace("", pd.NA)
    names = raw["company_name"].dropna().unique()
    companies = pd.DataFrame({
        "company_id": range(1, len(names) + 1),
        "original_name": names,
        "standardized_name": [standardize_company(n) for n in names],
    })
    company_ids = dict(zip(companies["original_name"], companies["company_id"]))

    postings = pd.DataFrame({
        "posting_id": raw["job_id"],
        "company_id": raw["company_name"].map(company_ids).astype("Int64"),
        "job_title": raw["title"],
        "location": raw["location"],
        "experience_level": raw["formatted_experience_level"],
        "salary_min": raw["min_salary"],
        "salary_med": raw["med_salary"],
        "salary_max": raw["max_salary"],
        "salary_currency": raw["currency"],
        "salary_period": raw["pay_period"],
        "annual_salary": annualize_salaries(raw),
    })

    print("Extracting skills from descriptions (a few minutes) ...")
    skill_ids, skills, links = {}, [], []
    for job_id, description, extra in zip(
            raw["job_id"], raw["description"], raw["skills_desc"]):
        text_ = " ".join(t for t in (description, extra) if isinstance(t, str))
        for written, canonical in extract_skills(text_).items():
            if written not in skill_ids:
                skill_ids[written] = len(skill_ids) + 1
                skills.append((skill_ids[written], written, canonical))
            links.append((job_id, skill_ids[written]))

    skills = pd.DataFrame(skills, columns=["skill_id", "original_skill", "standardized_skill"])
    links = pd.DataFrame(links, columns=["posting_id", "skill_id"])

    print("Writing to PostgreSQL ...")
    schema = (ROOT / "database" / "schema.sql").read_text()
    with get_engine().begin() as connection:
        connection.execute(text(schema))
        for name, table in [("companies", companies), ("postings", postings),
                            ("skills", skills), ("posting_skills", links)]:
            table.to_sql(name, connection, if_exists="append", index=False,
                         chunksize=2000, method="multi")
            print(f"  {name}: {len(table):,} rows")


if __name__ == "__main__":
    main()
