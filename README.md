# Pandas Sales Analysis

A real-world pandas mini project for cleaning messy sales data and preparing analytics-ready CSV files.

## Project Goal

The goal of this project is to take raw messy sales data and convert it into clean business-ready data.

## Tasks Performed

- Loaded raw sales data
- Inspected shape, columns, and datatypes
- Handled missing values
- Removed duplicate rows
- Fixed date formats
- Fixed wrong numeric values
- Created new useful columns
- Performed groupby analysis
- Created summary CSV files
- Saved cleaned dataset

## Folder Structure

```text
pandas-sales-analysis/
|-- data/
|   |-- raw_sales.csv
|   `-- cleaned_sales.csv
|-- outputs/
|   |-- monthly_revenue.csv
|   |-- category_summary.csv
|   |-- city_summary.csv
|   `-- top_customers.csv
|-- notebooks/
|   `-- sales_analysis.ipynb
|-- src/
|   `-- analysis.py
|-- README.md
`-- requirements.txt
```

## How to Run

```bash
pip install -r requirements.txt
python src/analysis.py
```

## Tools Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
