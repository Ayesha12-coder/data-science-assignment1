
import csv
import pandas as pd

# Read the original CSV and handle malformed rows
with open("data/raw/orders.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    rows = list(reader)

columns = rows[0]
data = []

for line_number, row in enumerate(rows[1:], start=2):

    original_length = len(row)

    # Keep extra values and fill missing fields
    extra_values = row[len(columns):] if len(row) > len(columns) else []
    row = row[:len(columns)]
    row = row + [""] * (len(columns) - len(row))

    record = dict(zip(columns, row))

    record["source_line_number"] = line_number
    record["row_structure_flag"] = original_length != len(columns)
    record["extra_values"] = " | ".join(extra_values)

    data.append(record)

# Create DataFrame
df = pd.DataFrame(data)

# Convert blank strings into missing values
for column in columns:
    df[column] = df[column].apply(
        lambda value: pd.NA if value.strip() == "" else value
    )

# Clean quantity
df["quantity"] = df["quantity"].replace("N/A", pd.NA)

quantity_numeric = pd.to_numeric(df["quantity"], errors="coerce")
df["quantity_issue_flag"] = quantity_numeric.isna()
df["quantity"] = quantity_numeric

# Clean unit price
df["unit_price"] = df["unit_price"].replace("?", pd.NA)

price_numeric = pd.to_numeric(df["unit_price"], errors="coerce")
df["unit_price_issue_flag"] = price_numeric.isna()
df["unit_price"] = price_numeric

# Standardize city names
df["city_original"] = df["city"]

df["city_normalized_flag"] = df["city"].isin(["KHI", "karachi"])

df["city"] = df["city"].replace({
    "KHI": "Karachi",
    "karachi": "Karachi"
})

# Convert order dates
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

# Add a flag for missing dates
df["order_date_issue_flag"] = df["order_date"].isna()

# Save cleaned dataset
df.to_csv("data/processed/orders_clean.csv", index=False)

print("Cleaning completed successfully!")
print("Rows in cleaned dataset:", len(df))
print("Cleaned file saved to data/processed/orders_clean.csv")
