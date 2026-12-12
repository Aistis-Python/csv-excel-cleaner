# CSV & Excel Data Cleaner and Merger

A lightweight, automated Python tool built with `pandas` and `openpyxl` to merge multiple messy CSV files, remove duplicate rows, trim extra whitespace, and export a clean, structured Excel (`.xlsx`) report.

## Features
- **Batch CSV Merging:** Combines multiple `.csv` files from a folder into a single unified dataset while tracking the source file name.
- **Automated Data Cleaning:** Strips accidental leading/trailing spaces and drops empty or duplicate records.
- **Excel Export:** Outputs a clean, ready-to-use `.xlsx` spreadsheet.

## Requirements
```bash
pip install pandas openpyxl
```

## Usage
1. Place your `.csv` files inside the `sample_data` folder.
2. Run the script:
```bash
python csv_excel_cleaner.py
```
3. Your cleaned report will be saved as `cleaned_report.xlsx`.
