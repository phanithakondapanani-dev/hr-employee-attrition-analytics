# HR Analytics & Employee Attrition

Guided portfolio project using a publicly accessible dataset. The starter implementation is AI-assisted; reproduce it, validate results, and document your own changes before presenting it as completed work.

## Business objective
HR Analytics & Employee Attrition: answer the business questions in the interview guide with reproducible metrics and practical recommendations.

## Setup (Python 3.10+)
1. Download the IBM fictional HR Analytics dataset from Kaggle. Save WA_Fn-UseC_-HR-Employee-Attrition.csv as data/input.csv. Check source terms before redistributing.
2. `python -m venv .venv` and activate it (`source .venv/bin/activate` on macOS; `.venv\Scripts\activate` on Windows).
3. `pip install -r requirements.txt`
4. `python run.py`
5. Open `output/dashboard.html` in a browser. SQL results and clean fact CSV are also generated.

## Files
- `run.py`: preparation, aggregation, SQL execution and interactive HTML dashboard generation.
- `sql/analysis.sql`: SQLite queries.
- `powerbi.md`: report construction and DAX measures.
- `interview.md`: practice and validation.

## Results to document after running
Record source and analyzed row counts, key metrics, three findings with supporting numbers, two recommendations, and one limitation. Do not invent results. Add your own dashboard screenshot after validating totals.

## Data attribution
https://www.kaggle.com/datasets/pavansubhash/ibm-hr-analytics-attrition-dataset

## Publish
Create a public GitHub repo under your own account. Upload this directory (excluding raw data and row-level outputs). After reviewing source terms and output contents, copy `output/dashboard.html` to `docs/index.html`, commit it and enable GitHub Pages from main /docs. Add its actual URL to this README and resume. The HTML uses Plotly, not Power BI; create the Power BI version separately.
