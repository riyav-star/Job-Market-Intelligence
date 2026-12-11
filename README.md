# Job Market Intelligence: Improving Salary Prediction Through Data Quality Management

CS210 Project - By: Riya Venkat

**Research Question:** How do removing duplicate postings, matching company names and
standardizing skills affect salary prediction accuracy?

**Finding:** none of the three strategies changed accuracy meaningfully (average MAE moved
by at most $108). Job title was by far the most informative feature.

## Data

[LinkedIn Job Postings (2023-2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings)
by arshkon, licensed CC BY-SA 4.0. Download it from Kaggle (free account required), unzip it
and copy `postings.csv` (about 500 MB) to `data/raw/postings.csv`. The data is not stored in
this repository.

## Setup (macOS)

Requires Python 3.9 or newer and PostgreSQL.

```bash
brew install postgresql@16 libomp
brew services start postgresql@16
"$(brew --prefix postgresql@16)/bin/createdb" job_market

python3 -m venv .venv && source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

On other systems, install PostgreSQL, create a database named `job_market` and set
`DATABASE_URL` in `.env`. Do not commit `.env`.

## Setup on Intel Macs (without Homebrew)

Install [Miniforge](https://github.com/conda-forge/miniforge), then run these from the
project folder:

```bash
source ~/miniforge3/bin/activate
conda create -y -n jobs python=3.12 postgresql=16 pandas numpy scipy scikit-learn xgboost matplotlib sqlalchemy psycopg2 python-dotenv
conda activate jobs
initdb -D ~/jobdb
pg_ctl -D ~/jobdb -l ~/jobdb.log start
createdb job_market
cp .env.example .env
```

## Run

```bash
python run_all.py --quick   # one split for the models, to check the setup
python run_all.py           # full run with three splits
```

The full run took roughly 15 minutes on a 2-core machine. `--quick` shortens only the model
training step. The import **drops and recreates** the project's tables in the database.

| Step | Script | Output |
|---|---|---|
| 1. Load data into PostgreSQL | `src/import_data.py` | database tables |
| 2. Representative SQL queries | `src/run_queries.py` | `reports/query_results/` |
| 3. Exploratory analysis | `src/eda.py` | `reports/figures/`, `salary_statistics.csv` |
| 4. Train and compare models | `src/train.py` | `model_comparison.csv`, `results_by_seed.csv`, `summary.json` |
| 5. Ablation and error analysis | `src/analyze.py` | `feature_ablation.csv`, `errors_by_*.csv` |

## Database Schema

```mermaid
erDiagram
    companies ||--o{ postings : "posts"
    postings ||--o{ posting_skills : "mentions"
    skills ||--o{ posting_skills : "appears in"
    companies {
        int company_id PK
        text original_name
        text standardized_name
    }
    postings {
        bigint posting_id PK
        int company_id FK
        text job_title
        text location
        varchar experience_level
        numeric salary_min
        numeric salary_med
        numeric salary_max
        varchar salary_currency
        varchar salary_period
        numeric annual_salary
    }
    skills {
        int skill_id PK
        varchar original_skill
        varchar standardized_skill
    }
    posting_skills {
        bigint posting_id PK, FK
        int skill_id PK, FK
    }
```

- `database/schema.sql`: tables, constraints, indexes and the `posting_features` view that
  the Python code reads.
- `database/queries.sql`: salary percentiles by experience level, skill salary premium
  (CTEs), skill co-occurrence (self-join), top companies per level (`RANK`), duplicate
  candidates (windowed `COUNT`) and company name variants (`STRING_AGG`).

## Project Structure

```
database/   schema and queries
src/        import, cleaning, features, EDA, models, analysis
reports/    figures and result tables
data/raw/   place postings.csv here
run_all.py  runs every step in order
```

## Method Summary

- Salaries are converted to annual amounts, and only USD salaries between $10,000 and $1,000,000 are included in model training.
- Duplicate postings are identified using job title, company, location, and salary.
- Technical skills are standardized by extracting them from job descriptions, since the dataset's skills table contains broad job categories rather than specific technical skills.
- Four models are evaluated: a median baseline, Ridge Regression, Random Forest, and XGBoost.
- Similar postings are kept in the same data split to prevent overlap between training and testing. Duplicate removal is applied only to training data, ensuring all experiments are evaluated on the same test postings.
