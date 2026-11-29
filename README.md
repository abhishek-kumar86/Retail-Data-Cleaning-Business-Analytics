# Retail Data Cleaning & Business Analytics Platform

**Capstone project | Google Colab | No prediction / No ML model**

## Problem statement
Online retail transaction data can contain missing customer identifiers, missing product descriptions, duplicate rows, returns, cancellation invoices, non-positive prices, and unusual values. These issues can distort business reports if they are not identified and handled carefully.

## Objective
Build a reproducible data-engineering and business-analytics workflow that:
1. Acquires and inspects the raw dataset.
2. Audits missing values, duplicates, types, and suspicious values.
3. Cleans and validates the data with transparent rules.
4. Creates business features such as revenue, transaction type, month, and hour.
5. Analyzes sales, products, countries, returns, and monthly trends.
6. Creates interactive Plotly visualizations.
7. Stores cleaned tables in SQLite and logs workflow run metrics.

## Dataset
UCI Online Retail dataset. The provided source file should be uploaded to the Colab notebook when prompted. The notebook accepts the ZIP file containing `Online Retail.xlsx`.

Dataset source: https://archive.ics.uci.edu/dataset/352/online+retail

## Problems identified in the supplied dataset (initial audit)
- 541,909 rows and 8 columns
- 135,080 missing CustomerID values
- 1,454 missing Description values
- 5,268 exact duplicate rows
- 10,624 negative Quantity rows
- 2,515 zero UnitPrice rows
- 2 negative UnitPrice rows
- 9,288 invoice rows whose InvoiceNo begins with C

Counts are from the uploaded raw file's initial inspection. The notebook recalculates them when run.

## Cleaning decisions
- Remove exact duplicate rows.
- Fill missing Description with `Unknown Product`.
- Keep missing CustomerID as missing and add `Customer_Status`; do not invent customer IDs.
- Keep negative quantities and classify them as returns.
- Mark invoice numbers beginning with C as cancellations.
- Keep non-positive UnitPrice rows in the audit data, but exclude them from positive-sales KPIs.
- Inspect outliers with IQR; do not automatically delete them.

## Project files
- `Retail_Data_Cleaning_Business_Analytics.ipynb` — complete Google Colab notebook.
- `requirements.txt` — Python packages used.
- `data/raw/` — place the original dataset here if running locally.
- `data/processed/` — generated cleaned CSV files (created when notebook runs).
- `reports/` — generated quality and workflow reports.

## Run in Google Colab
1. Upload this notebook to Google Colab.
2. Run cells from top to bottom.
3. When prompted, upload `online+retail.zip` (or the Excel file).
4. Review the audit counts, cleaning decisions, validation results, plots, and SQL output.
5. Download generated reports/CSV files from the Colab Files panel if required.

## GitHub upload
1. Create a new GitHub repository named `retail-data-cleaning-business-analytics`.
2. Set it to Public if your instructor requires a public repository.
3. Upload this README, notebook, requirements file, and `.gitignore`.
4. Do not upload large generated CSV outputs unless your instructor asks for them.
5. Add the dataset source link and attribution in the repository README (already included above).
6. Copy the repository URL into your capstone submission.

## Scope note
This is a data cleaning, engineering, and analytics project. It does not train or use a predictive ML model.
