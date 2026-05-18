import pandas as pd
import numpy as np
from ydata_profiling import ProfileReport

print("=" * 60)
print("  STEP 1: DOWNLOADING & LOADING TITANIC DATASET")
print("=" * 60)

# URL to fetch the raw Titanic dataset directly
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

print("[SUCCESS] Dataset loaded successfully!")
print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

print("=" * 60)
print("  STEP 2: PERFORMING BASIC MANUAL EDA STEPS")
print("=" * 60)

# Display basic structure in terminal
print("\n--- Missing Values Per Column ---")
print(df.isnull().sum())

# Basic data cleaning: Fill missing Age values with the median age
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill missing Embarked values with the most common port
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

print("\n[CLEANED] Handled basic missing values for 'Age' and 'Embarked'.")

print("\n=" * 60)
print("  STEP 3: GENERATING AUTOMATED YDATA-PROFILING REPORT")
print("=" * 60)
print("Please wait, analyzing data structures and building HTML elements...")

# Generate the automated professional profile report
profile = ProfileReport(df, title="Titanic Dataset EDA Report", explorative=True)

# Export the report to an HTML file as requested by your deliverables checklist
output_file = "report.html"
profile.to_file(output_file)

print(f"\n[SUCCESS] Generated assignment report: '{output_file}'")
print("Open this HTML file in your web browser to view the interactive charts!")
print("=" * 60)