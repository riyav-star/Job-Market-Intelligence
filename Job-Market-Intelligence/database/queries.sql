-- Representative queries. src/run_queries.py runs each one and saves the result.
-- Salary queries use USD postings between $10,000 and $1,000,000.

-- name: salary_by_experience
SELECT
    COALESCE(experience_level, 'Unknown') AS experience_level,
    COUNT(*) AS postings,
    ROUND(PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY annual_salary)::numeric) AS p25,
    ROUND(PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY annual_salary)::numeric) AS median,
    ROUND(PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY annual_salary)::numeric) AS p75
FROM postings
WHERE salary_currency = 'USD' AND annual_salary BETWEEN 10000 AND 1000000
GROUP BY 1
ORDER BY median DESC;

-- name: skill_salary_premium
WITH usd AS (
    SELECT posting_id, annual_salary FROM postings
    WHERE salary_currency = 'USD' AND annual_salary BETWEEN 10000 AND 1000000
), overall AS (
    SELECT PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY annual_salary) AS median FROM usd
), per_posting AS (
    SELECT DISTINCT ps.posting_id, s.standardized_skill
    FROM posting_skills ps JOIN skills s USING (skill_id)
)
SELECT
    k.standardized_skill AS skill,
    COUNT(*) AS postings,
    ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY u.annual_salary)::numeric) AS median_salary,
    ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY u.annual_salary) - o.median)::numeric)
        AS premium_over_overall
FROM per_posting k
JOIN usd u USING (posting_id)
CROSS JOIN overall o
GROUP BY k.standardized_skill, o.median
HAVING COUNT(*) >= 200
ORDER BY premium_over_overall DESC
LIMIT 10;

-- name: top_skill_pairs
WITH per_posting AS (
    SELECT DISTINCT ps.posting_id, s.standardized_skill AS skill
    FROM posting_skills ps JOIN skills s USING (skill_id)
)
SELECT a.skill AS skill_1, b.skill AS skill_2, COUNT(*) AS postings
FROM per_posting a
JOIN per_posting b ON a.posting_id = b.posting_id AND a.skill < b.skill
GROUP BY 1, 2
ORDER BY postings DESC
LIMIT 10;

-- name: top_paying_companies_per_level
WITH company_level AS (
    SELECT p.experience_level, c.standardized_name AS company,
           COUNT(*) AS postings, AVG(p.annual_salary) AS avg_salary
    FROM postings p JOIN companies c USING (company_id)
    WHERE p.salary_currency = 'USD' AND p.annual_salary BETWEEN 10000 AND 1000000
      AND p.experience_level IS NOT NULL
    GROUP BY 1, 2
    HAVING COUNT(*) >= 10
), ranked AS (
    SELECT *, RANK() OVER (PARTITION BY experience_level ORDER BY avg_salary DESC) AS rank
    FROM company_level
)
SELECT experience_level, rank, company, postings, ROUND(avg_salary) AS average_salary
FROM ranked
WHERE rank <= 3
ORDER BY experience_level, rank;

-- name: duplicate_candidates
WITH numbered AS (
    SELECT LOWER(TRIM(p.job_title)) AS title, c.standardized_name AS company,
           LOWER(TRIM(p.location)) AS location,
           COUNT(*) OVER (PARTITION BY LOWER(TRIM(p.job_title)), c.standardized_name,
                          LOWER(TRIM(p.location))) AS copies
    FROM postings p JOIN companies c USING (company_id)
)
SELECT DISTINCT title, company, location, copies
FROM numbered
WHERE copies > 1
ORDER BY copies DESC, title
LIMIT 10;

-- name: company_name_variants
SELECT standardized_name,
       COUNT(*) AS variants,
       STRING_AGG(original_name, ' | ' ORDER BY original_name) AS original_names
FROM companies
GROUP BY standardized_name
HAVING COUNT(*) > 1
ORDER BY variants DESC, standardized_name
LIMIT 10;
