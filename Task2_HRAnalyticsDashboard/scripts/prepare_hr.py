"""Clean the IBM HR Analytics data and add an attrition-risk score for Power BI.

Input : data/ibm_raw.csv (as downloaded, 1,470 employees)
Output: data/employees.csv (one row per employee, readable labels, risk score)
        data/model_report.json (how well the risk score works)
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA = Path(__file__).resolve().parent.parent / "data"

LABELS = {
    "Education": {1: "Below College", 2: "College", 3: "Bachelor", 4: "Master", 5: "Doctor"},
    "EnvironmentSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "JobInvolvement": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "JobSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "RelationshipSatisfaction": {1: "Low", 2: "Medium", 3: "High", 4: "Very High"},
    "WorkLifeBalance": {1: "Bad", 2: "Good", 3: "Better", 4: "Best"},
    "PerformanceRating": {1: "Low", 2: "Good", 3: "Excellent", 4: "Outstanding"},
}


def main():
    df = pd.read_csv(DATA / "ibm_raw.csv", encoding="utf-8-sig")
    assert df.shape == (1470, 35) and df.isna().sum().sum() == 0
    assert df["EmployeeNumber"].is_unique
    # columns with a single value carry no information
    constants = [c for c in df.columns if df[c].nunique() == 1]
    df = df.drop(columns=constants)

    df["Left"] = (df["Attrition"] == "Yes").astype(int)

    # attrition risk: out-of-fold predictions, so no employee is scored by a model that saw them
    features = [c for c in df.columns if c not in ("Attrition", "Left", "EmployeeNumber")]
    cats = [c for c in features if not pd.api.types.is_numeric_dtype(df[c])]
    nums = [c for c in features if c not in cats]
    pre = ColumnTransformer(
        [("num", StandardScaler(), nums), ("cat", OneHotEncoder(handle_unknown="ignore"), cats)]
    )
    model = make_pipeline(pre, LogisticRegression(max_iter=2000, C=0.5))
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    risk = cross_val_predict(model, df[features], df["Left"], cv=cv, method="predict_proba")[:, 1]
    auc = roc_auc_score(df["Left"], risk)
    df["AttritionRisk"] = risk.round(4)
    df["RiskBand"] = pd.cut(risk, [-0.01, 0.15, 0.40, 1.0], labels=["Low", "Medium", "High"])

    # readable labels next to the codes
    for col, mapping in LABELS.items():
        df[col + "Label"] = df[col].map(mapping)

    df["AgeGroup"] = pd.cut(df["Age"], [17, 24, 34, 44, 54, 100],
                            labels=["18-24", "25-34", "35-44", "45-54", "55+"])
    df["TenureBand"] = pd.cut(df["YearsAtCompany"], [-1, 1, 3, 5, 10, 100],
                              labels=["0-1 years", "2-3 years", "4-5 years", "6-10 years", "11+ years"])
    df["IncomeBand"] = pd.cut(df["MonthlyIncome"], [0, 3000, 6000, 10000, 100000],
                              labels=["Under 3,000", "3,000-5,999", "6,000-9,999", "10,000+"])

    # numeric sort keys so Power BI can order the text bands correctly
    for col in ["AgeGroup", "TenureBand", "IncomeBand", "RiskBand"]:
        df[col + "Sort"] = df[col].cat.codes + 1

    out = df.drop(columns=["Attrition"]).rename(columns={"Left": "AttritionFlag"})
    out.insert(1, "Attrition", df["Attrition"])
    out.to_csv(DATA / "employees.csv", index=False)

    base = df["Left"].mean()
    report = {
        "employees": int(len(df)),
        "left": int(df["Left"].sum()),
        "attrition_rate": round(float(base), 4),
        "columns_dropped_because_constant": constants,
        "model": "logistic regression (C=0.5), 5-fold out-of-fold predictions, seed 42",
        "roc_auc_out_of_fold": round(float(auc), 3),
        "left_rate_by_risk_band": {
            band: round(float(df.loc[df["RiskBand"] == band, "Left"].mean()), 3)
            for band in ["Low", "Medium", "High"]
        },
        "employees_by_risk_band": df["RiskBand"].value_counts().reindex(["Low", "Medium", "High"]).astype(int).to_dict(),
    }
    (DATA / "model_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print("columns:", len(out.columns), "rows:", len(out), np.round(out["AttritionRisk"].describe(), 3).to_dict())


if __name__ == "__main__":
    main()
