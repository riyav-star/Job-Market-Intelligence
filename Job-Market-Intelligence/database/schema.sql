-- Job market database (PostgreSQL). Recreated by src/import_data.py.
DROP VIEW IF EXISTS posting_features;
DROP TABLE IF EXISTS posting_skills, postings, skills, companies CASCADE;

CREATE TABLE companies (
    company_id        INT PRIMARY KEY,
    original_name     TEXT NOT NULL UNIQUE,
    standardized_name TEXT NOT NULL
);

CREATE TABLE postings (
    posting_id       BIGINT PRIMARY KEY,
    company_id       INT REFERENCES companies(company_id),
    job_title        TEXT,
    location         TEXT,
    experience_level VARCHAR(100),
    salary_min       NUMERIC(18, 2),
    salary_med       NUMERIC(18, 2),
    salary_max       NUMERIC(18, 2),
    salary_currency  VARCHAR(10),
    salary_period    VARCHAR(20)
        CHECK (salary_period IN ('YEARLY', 'MONTHLY', 'BIWEEKLY', 'WEEKLY', 'HOURLY')),
    annual_salary    NUMERIC(18, 2) CHECK (annual_salary > 0)
);

CREATE TABLE skills (
    skill_id           INT PRIMARY KEY,
    original_skill     VARCHAR(255) NOT NULL UNIQUE,
    standardized_skill VARCHAR(255) NOT NULL
);

CREATE TABLE posting_skills (
    posting_id BIGINT REFERENCES postings(posting_id) ON DELETE CASCADE,
    skill_id   INT REFERENCES skills(skill_id),
    PRIMARY KEY (posting_id, skill_id)
);

CREATE INDEX idx_postings_company ON postings(company_id);
CREATE INDEX idx_postings_experience ON postings(experience_level);
CREATE INDEX idx_posting_skills_skill ON posting_skills(skill_id);
CREATE INDEX idx_companies_standardized ON companies(standardized_name);

-- One row per posting with raw and standardized values, used for modeling.
CREATE VIEW posting_features AS
WITH skill_lists AS (
    SELECT
        ps.posting_id,
        STRING_AGG(s.original_skill, ';' ORDER BY s.original_skill) AS raw_skills,
        STRING_AGG(DISTINCT s.standardized_skill, ';') AS std_skills
    FROM posting_skills ps
    JOIN skills s ON s.skill_id = ps.skill_id
    GROUP BY ps.posting_id
)
SELECT
    p.posting_id,
    p.job_title,
    p.location,
    p.experience_level,
    c.original_name     AS raw_company,
    c.standardized_name AS std_company,
    k.raw_skills,
    k.std_skills,
    p.salary_currency,
    p.annual_salary
FROM postings p
LEFT JOIN companies c ON c.company_id = p.company_id
LEFT JOIN skill_lists k ON k.posting_id = p.posting_id;
