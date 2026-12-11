"""Build the modeling table and the five dataset versions."""
from preprocessing import MAX_PLAUSIBLE_SALARY, MIN_PLAUSIBLE_SALARY, clean_text

# version -> (remove duplicates, standardized companies, standardized skills)
VERSIONS = {
    "Original": (False, False, False),
    "Duplicates removed": (True, False, False),
    "Companies standardized": (False, True, False),
    "Skills standardized": (False, False, True),
    "All three": (True, True, True),
}

FEATURES = ["job_title", "location", "experience_level", "company", "skills"]


def prepare_modeling_data(df):
    """Keep USD postings with a plausible salary and add duplicate keys."""
    df = df[df["annual_salary"].notna()
            & (df["salary_currency"].astype("string").str.upper() == "USD")]
    plausible = df["annual_salary"].between(MIN_PLAUSIBLE_SALARY, MAX_PLAUSIBLE_SALARY)
    flagged, df = df[~plausible], df[plausible].copy()

    df["job_title"] = df["job_title"].map(clean_text)
    df["location"] = df["location"].map(clean_text)
    df["experience_level"] = df["experience_level"].map(clean_text).replace("", "unknown")
    for column in ["raw_company", "std_company"]:
        df[column] = df[column].map(clean_text)
    for column in ["raw_skills", "std_skills"]:
        df[column] = df[column].fillna("")

    for prefix in ["raw", "std"]:
        company = df[f"{prefix}_company"]
        # A posting with no company name is never called a duplicate.
        company = company.where(company != "", "id-" + df["posting_id"].astype(str))
        group = df["job_title"] + "|" + company + "|" + df["location"]
        df[f"{prefix}_group"] = group
        # Confirmed duplicate: same title, company, location AND salary.
        df[f"{prefix}_key"] = group + "|" + df["annual_salary"].round().astype(str)

    return df.reset_index(drop=True), flagged


def build_version(df, name):
    """Return the feature columns for one dataset version (same row order)."""
    _, std_company, std_skills = VERSIONS[name]
    out = df[["job_title", "location", "experience_level"]].copy()
    out["company"] = df["std_company" if std_company else "raw_company"].replace("", "unknown")
    out["skills"] = df["std_skills" if std_skills else "raw_skills"]
    return out


def training_rows(df, train_index, name):
    """Apply duplicate removal (if the version uses it) to training rows only."""
    remove, std_company, _ = VERSIONS[name]
    if not remove:
        return train_index
    key = "std_key" if std_company else "raw_key"
    return df.loc[train_index].drop_duplicates(subset=key).index
