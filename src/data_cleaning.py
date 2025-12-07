# -----------------------------------------------
# data_cleaning.py
# Purpose: Load messy sales data, clean it by fixing
# column names, converting types, removing negative
# values, standardizing product/category names, and
# saving a cleaned CSV.
# -----------------------------------------------

import pandas as pd

# Step 1: Load the raw CSV
def load_data(file_path: str):
    """
    Load CSV data from a file path into a pandas DataFrame.
    """
    df = pd.read_csv(file_path)
    return df

# Step 2: Clean column names
def clean_column_names(df):
    """
    Standardize column names: lowercase and replace spaces with underscores.
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df

# Step 3: Handle missing values and convert types
def handle_missing_values(df):
    """
    Convert price and qty to numeric, coerce errors to NaN, and fill missing values.
    Also fill missing product/category names.
    """
    # Convert to numeric, invalid values become NaN
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')

    # Fill NaN with 0
    df['price'] = df['price'].fillna(0)
    df['qty'] = df['qty'].fillna(0)

    # Fill missing product/category names
    df['prodname'] = df['prodname'].fillna("Unknown")
    df['category'] = df['category'].fillna("Unknown")

    return df

# Step 4: Remove invalid rows and clean text
def remove_invalid_rows(df):
    """
    Remove rows with negative prices/quantities,
    clean product/category names, remove quotes,
    and fix formatting of numbers.
    """
    # Remove negative prices and quantities
    df = df[df['price'] >= 0]
    df = df[df['qty'] >= 0]

    # Clean product names
    df['prodname'] = df['prodname'].str.strip().str.title()
    df['prodname'] = df['prodname'].str.replace(r'\s+', ' ', regex=True)

    # Clean categories: strip quotes, whitespace, capitalize
    df['category'] = df['category'].str.strip().str.replace('"', '').str.title()

    # Convert qty to integer
    df['qty'] = df['qty'].astype(int)

    # Round price to 2 decimals
    df['price'] = df['price'].round(2)

    return df

# Step 5: Run the pipeline
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
