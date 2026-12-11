# Job Market Intelligence: Improving Salary Prediction Through Data Quality Management

CS210 Project - By: Riya Venkat

**Research Question:** How do removing duplicate postings, matching company names and
standardizing skills affect salary prediction accuracy?

**Finding:** none of the three strategies changed accuracy meaningfully (average MAE moved
by at most $108). Job title was by far the most informative feature.

## Data

[LinkedIn Job Postings (2023-2024)](https://www.kaggle.com/datasets/arshkon/linkedin-job-postings)
by arshkon, licensed CC BY-SA 4.0. Download it from Kaggle (free account required), unzip it
and copy `postings.csv` (about 500 MB) to `data/raw/postings.csv`. 

## Get the Code

```bash
git clone https://github.com/riyav-star/Job-Market-Intelligence.git
cd Job-Market-Intelligence/Job-Market-Intelligence
mkdir -p data/raw
```

Then place `postings.csv` in `data/raw/`.

## Setup (macOS)

Requires Python 3.9 or newer and PostgreSQL 16.

1. Install PostgreSQL and required dependencies

```bash
brew install postgresql@16 libomp
brew services start postgresql@16
```

2. Create the project database

```bash
"$(brew --prefix postgresql@16)/bin/createdb" job_market
```

3. Create and activate a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install Python dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

5. Configure environment variables

```bash
echo 'DATABASE_URL=postgresql://localhost:5432/job_market' > .env
```

Update `DATABASE_URL` in `.env` if necessary. Do not commit `.env` to GitHub.

## Setup on Other Operating Systems

Install Python 3.9 or newer and PostgreSQL 16. Create a database named `job_market`, install the
dependencies from `requirements.txt`, and configure `DATABASE_URL` in your `.env` file.

## Setup on Intel Macs (without Homebrew)

Install [Miniforge](https://github.com/conda-forge/miniforge), then run these commands from the
project folder:

```bash
source ~/miniforge3/bin/activate
conda create -y -n jobs python=3.12 postgresql=16 pandas numpy scipy scikit-learn xgboost matplotlib sqlalchemy psycopg2 python-dotenv
conda activate jobs
```

Initialize and start PostgreSQL:

```bash
initdb -D ~/jobdb
pg_ctl -D ~/jobdb -l ~/jobdb.log start
createdb job_market
```

Configure the environment:

```bash
echo 'DATABASE_URL=postgresql://localhost:5432/job_market' > .env
```

Update `DATABASE_URL` in `.env` to match your PostgreSQL configuration.

## Run

Make sure PostgreSQL is running, the `job_market` database exists, and `postings.csv` is located at
`data/raw/postings.csv`.

Quick run (one model evaluation split to check the setup):

```bash
python run_all.py --quick
```

Full run (three evaluation splits):

```bash
python run_all.py
```

The full run takes approximately 15 minutes on a 2-core machine. The `--quick` option shortens the
model training step.

Note: The data import step drops and recreates the project's tables. Use a dedicated project
database because existing tables with the same names will be replaced.

| Step | Script | Output |
|---|---|---|
| 1. Load data into PostgreSQL | `src/import_data.py` | database tables |
| 2. Representative SQL queries | `src/run_queries.py` | `reports/query_results/` |
| 3. Exploratory analysis | `src/eda.py` | `reports/figures/`, `salary_statistics.csv` |
| 4. Train and compare models | `src/train.py` | `model_comparison.csv`, `results_by_seed.csv`, `summary.json` |
| 5. Ablation and error analysis | `src/analyze.py` | `feature_ablation.csv`, `errors_by_*.csv` |
| 6. Format result tables | `src/tables.py` | `reports/tables.md` |

## Run on CodeBench

CodeBench is a JupyterHub, so everything runs from its terminal.

1. Open CodeBench from the course page and click **Jupyter** or **Code** to open JupyterHub.
2. Open a terminal: in the file browser, click **New**, then **Terminal**.
3. Download the project:

```bash
git clone https://github.com/riyav-star/Job-Market-Intelligence.git
cd Job-Market-Intelligence/Job-Market-Intelligence
mkdir -p data/raw
```

4. Upload `postings.csv` into `Job-Market-Intelligence/Job-Market-Intelligence/data/raw/`. In the file browser, open that folder and click **Upload**. If the file is too large to upload, upload a zip of it and unzip it in the terminal:

```bash
unzip postings.zip -d data/raw
```

5. Install the Python packages:

```bash
pip install --user -r requirements.txt
```

6. Install and start PostgreSQL in your own account (skip this step if CodeBench provides a database):

```bash
conda install -y -c conda-forge postgresql=16
initdb -D ~/jobdb
pg_ctl -D ~/jobdb -l ~/jobdb.log start
createdb job_market
```

7. Tell the code where the database is:

```bash
echo 'DATABASE_URL=postgresql://localhost:5432/job_market' > .env
```

8. Run the project:

```bash
python run_all.py --quick
python run_all.py
```

The first command checks the setup with one split. The second is the full run.

9. Open the results from the file browser: charts are in `reports/figures/`, tables are in `reports/tables.md`, and the CSV files are in `reports/`.

If CodeBench stops your session, restart the database before running again:

```bash
pg_ctl -D ~/jobdb -l ~/jobdb.log start
```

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
