import pandas as pd
from pathlib import Path
import sqlite3
import plotly.express as px
import html
import argparse

BASE = Path(__file__).resolve().parent


def analyze(raw):
    d = raw.rename(
        columns={
            "EmployeeNumber": "employee",
            "Attrition": "attrition",
            "Department": "department",
            "MonthlyIncome": "income",
            "YearsAtCompany": "tenure",
            "JobSatisfaction": "satisfaction",
            "OverTime": "overtime",
        }
    )
    d = d[
        [
            "employee",
            "attrition",
            "department",
            "income",
            "tenure",
            "satisfaction",
            "overtime",
        ]
    ].copy()
    assert d.employee.is_unique and not d.isna().any().any()
    assert set(d.attrition.unique()) <= {"Yes", "No"}
    d["left_company"] = (d.attrition == "Yes").astype(int)

    def summary(col):
        x = d.groupby(col, as_index=False).agg(
            employees=("employee", "count"),
            leavers=("left_company", "sum"),
            average_income=("income", "mean"),
        )
        x["attrition_pct"] = 100 * x.leavers / x.employees
        return x

    return (
        d,
        {
            "Department": summary("department"),
            "Overtime": summary("overtime"),
            "Job satisfaction": summary("satisfaction"),
        },
        {
            "Employees in sample": len(d),
            "Leavers": d.left_company.sum(),
            "Attrition share %": 100 * d.left_company.mean(),
            "Mean tenure years": d.tenure.mean(),
        },
        [
            ("Department", "department", "attrition_pct", "bar"),
            ("Overtime", "overtime", "attrition_pct", "bar"),
            ("Job satisfaction", "satisfaction", "attrition_pct", "bar"),
        ],
    )


def main():
    parser = argparse.ArgumentParser(description="Build the analytics dashboard.")
    parser.add_argument(
        "dataset",
        nargs="?",
        type=Path,
        default=BASE / "data" / "input.csv",
        help="Path to the downloaded dataset, in quotes if it contains spaces.",
    )
    src = parser.parse_args().dataset
    suffix = src.suffix.lower()
    if suffix not in (".csv", ".xlsx"):
        parser.error("Choose a dataset ending in " + ", ".join((".csv", ".xlsx")))
    if not src.is_file():
        parser.error(
            f"Dataset not found: {src}. Download it using the README link and pass its path."
        )
    raw = (
        pd.read_csv(src, encoding="utf-8-sig")
        if suffix == ".csv"
        else pd.read_excel(src)
    )
    data, tables, kpis, charts = analyze(raw)
    out = BASE / "output"
    out.mkdir(exist_ok=True)
    data.to_csv(out / "fact.csv", index=False)
    with sqlite3.connect(out / "analysis.sqlite") as conn:
        data.to_sql("fact", conn, if_exists="replace", index=False)
        for i, query in enumerate(
            (BASE / "sql" / "analysis.sql").read_text().split(";")
        ):
            if query.strip():
                pd.read_sql_query(query, conn).to_csv(
                    out / f"sql_result_{i+1}.csv", index=False
                )
    for i, (name, table) in enumerate(tables.items()):
        table.to_csv(out / f"table_{i+1}.csv", index=False)
    parts = [
        '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>HR Analytics & Employee Attrition</title><style>body{font-family:system-ui;background:#f3f6fa;color:#16304a;margin:0;padding:32px}main{max-width:1200px;margin:auto}.cards{display:flex;gap:12px;flex-wrap:wrap}.kpi,section{background:white;padding:20px;border-radius:10px;margin:12px 0}.kpi{flex:1;min-width:130px}strong{display:block;font-size:26px}small{color:#53677c}</style></head><body><main><h1>HR Analytics & Employee Attrition</h1>',
        '<p>Public dataset portfolio analysis · Hover and zoom charts to explore</p><div class="cards">',
    ]
    for name, value in kpis.items():
        parts.append(
            f'<div class="kpi"><small>{html.escape(name)}</small><strong>{value:,.2f}</strong></div>'
        )
    parts.append(
        "</div><p>Source rows: "
        + str(len(raw))
        + " · Analyzed rows: "
        + str(len(data))
        + "</p>"
    )
    for i, (name, x, y, kind) in enumerate(charts):
        fig = (px.line if kind == "line" else px.bar)(
            tables[name], x=x, y=y, title=name, template="plotly_white"
        )
        parts.append(
            "<section>"
            + fig.to_html(
                full_html=False,
                include_plotlyjs=True if i == 0 else False,
                config={"responsive": True},
            )
            + "</section>"
        )
    parts.append(
        '<p>Source: <a href="https://www.kaggle.com/datasets/pavansubhash/ibm-hr-analytics-attrition-dataset">https://www.kaggle.com/datasets/pavansubhash/ibm-hr-analytics-attrition-dataset</a></p></main></body></html>'
    )
    (out / "dashboard.html").write_text("".join(parts), encoding="utf-8")
    print("Source rows:", len(raw), "Analyzed rows:", len(data))
    print(kpis)


if __name__ == "__main__":
    main()
