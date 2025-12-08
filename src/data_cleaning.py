import pandas as pd
import numpy as np

# loads messy sales data, cleans it, and saves the final result

# data loading:
def load_data(file_path: str):
    # loads data from the csv file into a Pandas DataFrame to set up data for cleaning steps
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return None
    
# column standardization
def clean_column_names(df):
    # converts column headers to lowercase and replace spaces with underscores to be consistent and prevent errors during column referencing
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('[^a-z0-9_]', '', regex=True)
    return df

# handling missing values:
def handle_missing_values(df):
    # removes rows missing 'price' or 'quantity' value since missing entries cannot be safely filled
    df_cleaned = df.dropna(subset=['price', 'quantity'])
    return df_cleaned

# string cleaning:
def strip_whitespace_from_strings(df, columns):
    # removes whitespace from string columns to prevent double values 
    for col in columns:
        if df[col].dtype == 'object':
            df[col] = df[col].str.strip()
    return df

# removing invalid rows:
def remove_invalid_rows(df):
    # removes rows with prices or quantities that are negative/zero since they're irrational in real sales and are errors
    # columns are numeric first
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    
    df_valid = df[(df['price'] > 0) & (df['quantity'] > 0)].copy()
    return df_valid

# main code execution
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    print("Starting data cleaning pipeline...")

    df_raw = load_data(raw_path)

    if df_raw is not None:
        
        df_clean = clean_column_names(df_raw)
        
        string_cols = ['product_name', 'category'] 
        df_clean = strip_whitespace_from_strings(df_clean, string_cols)
        
        df_clean = handle_missing_values(df_clean)
        df_clean = remove_invalid_rows(df_clean)
        
        df_clean.to_csv(cleaned_path, index=False)
        
        print("\nCleaning complete. Data saved to:", cleaned_path)
        print("\nFirst few rows of cleaned data:")
        print(df_clean.head())
    else:
        print("\nPipeline terminated due to file error.")