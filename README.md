
# Data Detective - Data Cleaning Assignment

## Project Overview
This project analyzes and cleans an online shop orders dataset (`orders.csv`) to improve its data quality.

## Dataset
- Original file: `data/raw/orders.csv`
- Cleaned file: `data/processed/orders_clean.csv`
- Original records: 200
- Cleaned records: 200

## Project Structure
- `data/raw/` - Original CSV file
- `data/processed/` - Cleaned CSV file
- `data_cleaning.py` - Data cleaning script
- `README.md` - Project instructions

## Cleaning Performed
- Handled malformed CSV rows.
- Converted invalid quantities and prices into missing values.
- Standardized city names.
- Converted order dates into date format.
- Added flags to identify unusual or missing values.
- Preserved all original records.

## Testing
Six assert tests were performed to check:
- Number of rows.
- Unique order IDs.
- Valid categories.
- Quantity range.
- Unit price range.
- Valid city names.
