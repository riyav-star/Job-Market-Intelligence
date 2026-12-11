"""Feature ablation and error analysis on the fully cleaned version."""
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline

from database import ROOT, load_postings
from evaluate import evaluate_model
from feature_engineering import (
    FEATURES, build_version, prepare_modeling_data, training_rows)
from train import SEEDS, build_models, build_preprocessor

REPORTS = ROOT / "reports"
def split(df, seed):
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=seed)
    train_pos, test_pos = next(splitter.split(df, groups=df["std_group"]))
    train = training_rows(df, df.index[train_pos], "All three")
    test = df.loc[df.index[test_pos]].drop_duplicates(subset="std_key").index
    return train, test


def fit_predict(X, y, train, test, seed, model="Random Forest"):
    pipeline = Pipeline([("features", build_preprocessor()),
                         ("model", build_models(seed)[model])])
    pipeline.fit(X.loc[train], y.loc[train])
    return pipeline.predict(X.loc[test])


def ablation(df, X, y):
    """Remove one feature at a time (XGBoost) and measure the rise in error."""
    rows = []
    for seed in SEEDS:
        train, test = split(df, seed)
        for removed in ["none", *FEATURES]:
            features = X.copy()
            if removed != "none":
                # The same value in every row carries no information.
                features[removed] = "withheld"
            prediction = fit_predict(features, y, train, test, seed, "XGBoost")
            rows.append({"seed": seed, "removed": removed,
                         **evaluate_model(y.loc[test], prediction)})
    table = pd.DataFrame(rows).groupby("removed", sort=False)[["MAE", "RMSE", "R2"]].mean()
    table.round(4).to_csv(REPORTS / "feature_ablation.csv")
    print(table.round(3))


def errors(df, X, y):
    """Where does the best model (Random Forest) miss?"""
    parts = []
    for seed in SEEDS:
        train, test = split(df, seed)
        prediction = fit_predict(X, y, train, test, seed)
        part = df.loc[test, ["experience_level"]].copy()
        part["actual"] = y.loc[test]
        part["predicted"] = prediction
        parts.append(part)
    result = pd.concat(parts)
    result["error"] = result["predicted"] - result["actual"]
    result["salary_band"] = pd.cut(
        result["actual"], [0, 50_000, 100_000, 150_000, 200_000, float("inf")],
        labels=["under $50k", "$50k-100k", "$100k-150k", "$150k-200k", "over $200k"])
    for column in ["salary_band", "experience_level"]:
        table = result.groupby(column, observed=True).agg(
            postings=("error", lambda e: round(len(e) / len(SEEDS))),
            MAE=("error", lambda e: e.abs().mean()),
            mean_error=("error", "mean"))
        table.round(0).to_csv(REPORTS / f"errors_by_{column}.csv")
        print(table.round(0))


def main():
    df, _ = prepare_modeling_data(load_postings())
    X = build_version(df, "All three")[FEATURES]
    y = df["annual_salary"].astype(float)
    ablation(df, X, y)
    errors(df, X, y)


if __name__ == "__main__":
    main()
