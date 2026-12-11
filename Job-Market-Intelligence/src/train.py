"""Train a median baseline, Ridge, Random Forest and XGBoost on all five versions.

The train/test split keeps postings with the same title, company and location
on one side, and every version is scored on the SAME de-duplicated test
postings, so differences come from the cleaning and not from the test set.
"""
import argparse
import json

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBRegressor

from database import ROOT, load_postings
from evaluate import evaluate_model
from feature_engineering import (
    FEATURES, VERSIONS, build_version, prepare_modeling_data, training_rows)

SEEDS = [42, 7, 2024]
REPORTS = ROOT / "reports"


def split_skills(value):
    return value.split(";") if value else []


def build_preprocessor():
    return ColumnTransformer([
        ("job_title", TfidfVectorizer(ngram_range=(1, 2), min_df=3, max_features=3000),
         "job_title"),
        ("skills", CountVectorizer(analyzer=split_skills, binary=True), "skills"),
        ("categorical", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=3),
         ["location", "experience_level", "company"]),
    ])


def build_models(seed):
    return {
        "Median Baseline": DummyRegressor(strategy="median"),
        "Ridge Regression": Ridge(alpha=1.0),
        "Random Forest": RandomForestRegressor(
            n_estimators=100, min_samples_leaf=2, max_features=0.05,
            random_state=seed, n_jobs=-1),
        "XGBoost": XGBRegressor(
            n_estimators=400, max_depth=6, learning_rate=0.1, subsample=0.8,
            colsample_bytree=0.8, random_state=seed, n_jobs=-1,
            objective="reg:squarederror"),
    }


def main(seeds):
    REPORTS.mkdir(exist_ok=True)
    everything = load_postings()
    df, flagged = prepare_modeling_data(everything)
    flagged.drop(columns=["raw_skills", "std_skills"]).to_csv(
        REPORTS / "salary_flags.csv", index=False)
    print(f"Modeling postings: {len(df):,} (flagged salaries: {len(flagged):,})")

    rows, sizes = [], {}
    for seed in seeds:
        splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=seed)
        train_pos, test_pos = next(splitter.split(df, groups=df["std_group"]))
        train_index = df.index[train_pos]
        test_index = df.loc[df.index[test_pos]].drop_duplicates(subset="std_key").index

        for version in VERSIONS:
            X = build_version(df, version)[FEATURES]
            y = df["annual_salary"].astype(float)
            keep = training_rows(df, train_index, version)
            sizes.setdefault(version, {"train": len(keep), "test": len(test_index)})
            for name, model in build_models(seed).items():
                pipeline = Pipeline([("features", build_preprocessor()), ("model", model)])
                pipeline.fit(X.loc[keep], y.loc[keep])
                scores = evaluate_model(y.loc[test_index], pipeline.predict(X.loc[test_index]))
                rows.append({"seed": seed, "version": version, "model": name, **scores})
                print(f"seed {seed} | {version:22} | {name:15} | "
                      f"MAE {scores['MAE']:,.0f} | R2 {scores['R2']:.3f}")

    results = pd.DataFrame(rows)
    results.to_csv(REPORTS / "results_by_seed.csv", index=False)
    comparison = results.groupby(["version", "model"], sort=False)[["MAE", "RMSE", "R2"]].mean()
    comparison.round(4).to_csv(REPORTS / "model_comparison.csv")

    usd = df["annual_salary"].astype(float)
    summary = {
        "total_postings": len(everything),
        "with_salary": int(everything["annual_salary"].notna().sum()),
        "median_all_salaries": float(everything["annual_salary"].median()),
        "mean_all_salaries": float(everything["annual_salary"].mean()),
        "modeling_postings": len(df),
        "median_modeling": float(usd.median()),
        "mean_modeling": float(usd.mean()),
        "flagged_salaries": len(flagged),
        "duplicates_raw": int(df.duplicated("raw_key").sum()),
        "duplicates_std": int(df.duplicated("std_key").sum()),
        "company_names_raw": int(df["raw_company"].nunique()),
        "company_names_std": int(df["std_company"].nunique()),
        "skill_variants_raw": len({s for v in df["raw_skills"] for s in split_skills(v)}),
        "skill_variants_std": len({s for v in df["std_skills"] for s in split_skills(v)}),
        "version_sizes": sizes,
        "seeds": seeds,
    }
    (REPORTS / "summary.json").write_text(json.dumps(summary, indent=2))
    print("\n", comparison.round(3), sep="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="one seed only")
    main(SEEDS[:1] if parser.parse_args().quick else SEEDS)
