"""Cleaning rules: text, company names, skills and salaries."""
import re

import numpy as np
import pandas as pd

PERIOD_MULTIPLIER = {
    "YEARLY": 1, "MONTHLY": 12, "BIWEEKLY": 26, "WEEKLY": 52, "HOURLY": 2080,
}

# Annual salaries outside this range are treated as likely entry or pay-period
# errors. They are logged to reports/salary_flags.csv and left out of modeling.
MIN_PLAUSIBLE_SALARY = 10_000
MAX_PLAUSIBLE_SALARY = 1_000_000

LEGAL_SUFFIXES = {
    "inc", "incorporated", "llc", "ltd", "limited", "corp", "corporation",
    "co", "company", "plc", "llp", "lp",
}

# Add only variations you have checked by hand.
COMPANY_MAPPING = {
    "amazon.com": "amazon",
    "amazon web services (aws)": "amazon web services",
}

# canonical skill -> (case-insensitive aliases, case-sensitive aliases)
# Case-sensitive patterns protect short words such as "ML" (vs. "mL").
SKILLS = {
    "javascript": ([r"javascript", r"java script", r"(?<![.\w])js"], []),
    "typescript": ([r"typescript"], []),
    "python": ([r"python ?3?", r"(?<![.\w])py(?![.\w])"], []),
    "java": ([r"java(?! ?script)"], []),
    "c++": ([r"c\+\+"], []),
    "c#": ([r"c#", r"c sharp"], []),
    "go": ([r"golang"], []),
    "r": ([r"rstudio", r"r programming"], []),
    "sql": ([r"sql"], []),
    "postgresql": ([r"postgresql", r"postgres"], []),
    "mysql": ([r"mysql"], []),
    "mongodb": ([r"mongodb", r"mongo db"], []),
    "html": ([r"html5?"], []),
    "css": ([r"css3?"], []),
    "react": ([r"react\.js", r"reactjs"], [r"React(?! to\b| quickly)"]),
    "node.js": ([r"node\.js", r"nodejs"], []),
    "angular": ([r"angular\.?js", r"angular"], []),
    "aws": ([r"aws", r"amazon web services"], []),
    "azure": ([r"azure"], []),
    "google cloud": ([r"google cloud(?: platform)?"], [r"GCP"]),
    "docker": ([r"docker"], []),
    "kubernetes": ([r"kubernetes", r"k8s"], []),
    "linux": ([r"linux"], []),
    "git": ([r"git(?:hub|lab)?"], []),
    "machine learning": ([r"machine[- ]learning"], [r"ML"]),
    "artificial intelligence": ([r"artificial intelligence"], [r"AI"]),
    "data analysis": ([r"data analysis", r"data analytics"], []),
    "excel": ([r"microsoft excel", r"ms excel"], [r"Excel(?! in\b| at\b)"]),
    "power bi": ([r"power ?bi"], []),
    "tableau": ([r"tableau"], []),
    "salesforce": ([r"salesforce(?:\.com)?"], []),
    "sap": ([], [r"SAP"]),
    "spark": ([r"apache spark", r"pyspark", r"spark sql"], []),
    "tensorflow": ([r"tensor ?flow"], []),
    "pytorch": ([r"pytorch"], []),
    "rest api": ([r"restful apis?"], [r"REST APIs?"]),
    "agile": ([r"agile"], []),
    "project management": ([r"project management"], []),
}


def _compile(index, flags):
    groups, names = [], {}
    patterns = [(skill, p) for skill, spec in SKILLS.items() for p in spec[index]]
    # Longest first, so "java script" wins over "java".
    patterns.sort(key=lambda item: -len(item[1]))
    for number, (skill, pattern) in enumerate(patterns):
        names[f"s{number}"] = skill
        groups.append(f"(?P<s{number}>{pattern})")
    regex = re.compile(r"(?<![\w+#])(?:" + "|".join(groups) + r")(?![\w+#])", flags)
    return regex, names


_PATTERNS = [_compile(0, re.IGNORECASE), _compile(1, 0)]


def find_skill_mentions(text):
    """Return (text as written, canonical skill) pairs found in one posting."""
    if not isinstance(text, str):
        return []
    spans = []
    for regex, names in _PATTERNS:
        for match in regex.finditer(text):
            spans.append((match.start(), -match.end(), match.group(0), names[match.lastgroup]))
    mentions, covered = [], 0
    # Skip a match inside a longer one ("Excel" within "Microsoft Excel").
    for _, negative_end, matched, canonical in sorted(spans):
        if -negative_end > covered:
            covered = -negative_end
            mentions.append((matched, canonical))
    return mentions


def extract_skills(text):
    """Return {skill as written (lowercase): canonical skill} for one posting."""
    return {" ".join(matched.lower().split()): canonical
            for matched, canonical in find_skill_mentions(text)}


def clean_text(value):
    """Lowercase and collapse whitespace. Missing values become ''."""
    if pd.isna(value):
        return ""
    return " ".join(str(value).lower().split())


def standardize_company(name):
    """Map company name variations ('Acme, Inc.' / 'ACME') to one name."""
    cleaned = clean_text(name)
    if cleaned in COMPANY_MAPPING:
        return COMPANY_MAPPING[cleaned]
    words = re.sub(r"[.,'\"()]", "", cleaned).replace("&", " and ").split()
    while len(words) > 1 and words[-1] in LEGAL_SUFFIXES:
        words.pop()
    result = " ".join(words) or cleaned
    return COMPANY_MAPPING.get(result, result)


def annualize_salaries(df):
    """Annual salary from med_salary, otherwise the min/max midpoint."""
    pay = df[["min_salary", "med_salary", "max_salary"]].apply(
        pd.to_numeric, errors="coerce")
    pay = pay.where(pay > 0)
    value = pay["med_salary"].fillna(pay[["min_salary", "max_salary"]].mean(axis=1))
    multiplier = df["pay_period"].astype(str).str.upper().map(PERIOD_MULTIPLIER)
    return (value * multiplier).replace([np.inf, -np.inf], np.nan)
