import pandas as pd

# Load the cleaned dataset
try:
    df = pd.read_csv("walmart_clean.csv")

    # Check for empty or malformed files
    if df.empty:
        print("The CSV file is empty. Please check your cleaning script.")
    else:
        # 1. Display data dimensions (rows, columns)
        print("Data Dimensions (Rows, Columns):", df.shape)

        # 2. Check for missing values in all columns
        print("\nMissing Values per Column:")
        print(df.isnull().sum().to_markdown())

        # 3. Verify data types
        print("\nColumn Data Types:")
        print(df.info())

        # 4. Display a statistical summary for numerical columns
        print("\nStatistical Summary of Numerical Data:")
        print(df.describe().to_markdown())
        
        # 5. Check for unique values in categorical columns to identify duplicates
        print("\nNumber of Unique Values in Key Columns:")
        for col in ['City', 'Branch', 'category', 'payment_method']:
            print(f"- {col}: {df[col].nunique()} unique values")

        # Final readiness check
        if df.isnull().sum().sum() == 0:
            print("\n✅ The data is clean and ready to be imported into MySQL for your dashboard!")
        else:
            print("\n❌ The data still contains missing values. Please review the cleaning script.")

except FileNotFoundError:
    print("Error: The 'walmart_clean.csv' file was not found. Please ensure the file is in the same directory.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")