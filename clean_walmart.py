import pandas as pd
import numpy as np

# This is the complete and corrected script to clean the data.
# It addresses the missing values and ensures all data types are correct.

try:
    # Load the original dataset
    df = pd.read_csv("Walmart.csv")

    # --- Data Cleaning and Transformation ---

    # 1. Remove '$' sign from unit_price and convert to float
    # The errors='coerce' argument will replace any non-numeric values with NaN
    df["unit_price"] = pd.to_numeric(df["unit_price"].replace(r'[\$,]', '', regex=True), errors='coerce')

    # 2. Convert 'date' to proper YYYY-MM-DD format
    df["sales_date"] = pd.to_datetime(df["date"], format="%d/%m/%y").dt.date

    # 3. Ensure 'time' column is proper time format
    df["sales_time"] = pd.to_datetime(df["time"], format="%H:%M:%S").dt.time

    # 4. Drop the original 'date' and 'time' columns
    df.drop(columns=['date', 'time'], inplace=True)

    # --- Handling Missing Values ---

    # We need to fill or drop the 31 missing values in 'unit_price' and 'quantity'
    # For a sales dashboard, it's best to drop these rows as they represent incomplete transactions.
    df.dropna(subset=['unit_price', 'quantity'], inplace=True)

    # --- Final Data Inspection ---
    print("Cleaned data overview:")
    print(df.info())

    # --- Save the cleaned dataset ---
    df.to_csv("walmart_clean.csv", index=False, encoding="utf-8")

    print("\nData cleaned successfully! The file is now ready for SQL queries.")
    print(df.head())

except FileNotFoundError:
    print("Error: The 'Walmart.csv' file was not found. Please make sure the file is in the same directory as the script.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")