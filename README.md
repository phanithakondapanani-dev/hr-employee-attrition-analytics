# HR Analytics & Employee Attrition

Compare the share of employees flagged as having left across departments, overtime groups, and satisfaction levels.

## Run the dashboard

Download the dataset from [IBM HR Analytics dataset on Kaggle](https://www.kaggle.com/datasets/pavansubhash/ibm-hr-analytics-attrition-dataset). Download and unzip the archive, then use **WA_Fn-UseC_-HR-Employee-Attrition.csv**. Keep the original filename.

Open a terminal in this project folder. With Python 3.10 or newer, use the block for your computer. Replace the quoted example with the actual file path.

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py "/path/to/WA_Fn-UseC_-HR-Employee-Attrition.csv"
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe run.py "C:\path\to\WA_Fn-UseC_-HR-Employee-Attrition.csv"
```

Open `output/dashboard.html` in your browser. For future runs, use just the last command. The `output/` folder also contains the cleaned data, summary tables, and SQL results.

## Validated sample results

1,470 fictional employees, 237 leavers, and 16.12% attrition share. The results describe the sample and cannot establish causes.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
