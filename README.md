# HR Analytics & Employee Attrition

Compare the share of employees flagged as having left across departments, overtime groups, and satisfaction levels.

## Findings

The fictional sample contained **1,470 employees**, of whom **237 were flagged as having left** (16.12%).

- **Overtime groups differed by 20.09 percentage points.** Attrition was 30.53% for employees with overtime (127 of 416) and 10.44% for employees without overtime (110 of 1,054).
- **Sales had the highest department attrition share** at 20.63% (92 of 446), compared with 13.84% in Research & Development (133 of 961).
- **Compare similar roles within departments** before drawing conclusions about the overtime gap. The figures describe associations in a fictional sample.

## Dashboard preview

![HR dashboard showing staff and attrition KPIs and comparisons by department, overtime, and job satisfaction](docs/images/dashboard.png)

## Dataset and attribution

IBM **HR Analytics Employee Attrition & Performance**, a fictional employee dataset. See the [Kaggle listing](https://www.kaggle.com/datasets/pavansubhash/ibm-hr-analytics-attrition-dataset) and the [IBM GitHub CSV used for validation](https://github.com/IBM/employee-attrition-aif360/blob/master/data/emp_attrition.csv).

## Run the dashboard

Download the CSV from either dataset link. Extract it first if you downloaded the Kaggle archive. Keep the original filename.

Open a terminal in this project folder. With Python 3.10 or newer, use the block for your computer. Replace the quoted example with the actual file path.

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py "/path/to/emp_attrition.csv"
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe run.py "C:\path\to\emp_attrition.csv"
```

Open `output/dashboard.html` in your browser. For future runs, use just the last command. The `output/` folder also contains the cleaned data, summary tables, and SQL results.

## Validation

The pipeline ran end to end on the sample above. Headline metrics and SQL exports were checked against calculations from the source file, and all three dashboard charts were rendered in Chrome.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
