import pandas as pd
import numpy as np

# ==========================
# LOAD DATASET
# ==========================

file_path = "Project-Management-Sample-Data (1).xlsx"

try:
    df = pd.read_excel(file_path)
    print("Dataset Loaded Successfully!\n")
except Exception as e:
    print("Error Loading Dataset:", e)

# ==========================
# DATA OVERVIEW
# ==========================

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# ==========================
# MISSING VALUE ANALYSIS
# ==========================

print("\nMissing Values:")
print(df.isnull().sum())

# ==========================
# DUPLICATE ANALYSIS
# ==========================

duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

# ==========================
# CLEAN COLUMN NAMES
# ==========================

df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
)

print("\nUpdated Column Names:")
print(df.columns.tolist())

# ==========================
# REMOVE DUPLICATES
# ==========================

df = df.drop_duplicates()

# ==========================
# HANDLE MISSING VALUES
# ==========================

for column in df.columns:
    if df[column].dtype == "object":
        df[column] = df[column].fillna("Unknown")

# ==========================
# DATE CONVERSION
# ==========================

date_columns = []

for col in df.columns:
    if "Date" in col:
        date_columns.append(col)

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# ==========================
# FEATURE ENGINEERING
# ==========================

# Duration Calculation

if "Start_Date" in df.columns and "End_Date" in df.columns:
    df["Duration_Days"] = (
        df["End_Date"] - df["Start_Date"]
    ).dt.days

# Task Status

if "Progress" in df.columns:

    def get_status(progress):

        if progress >= 1:
            return "Completed"

        elif progress > 0:
            return "In Progress"

        else:
            return "Not Started"

    df["Task_Status"] = df["Progress"].apply(get_status)

# Month Extraction

if "Start_Date" in df.columns:
    df["Start_Month"] = df["Start_Date"].dt.month_name()

# Progress Percentage

if "Progress" in df.columns:
    df["Progress_Percentage"] = df["Progress"] * 100

# ==========================
# FINAL DATA QUALITY CHECK
# ==========================

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicates:")
print(df.duplicated().sum())

# ==========================
# SAVE CLEANED DATA
# ==========================

output_file = "cleaned_project_management_data.csv"

df.to_csv(output_file, index=False)

print(f"\nCleaned dataset saved as: {output_file}")

# ==========================
# SAMPLE OUTPUT
# ==========================

print("\nPreview of Cleaned Dataset:")
print(df.head())
