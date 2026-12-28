import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/raw/Textile_sales_data.csv")

# 1. Display column names
print("COLUMN NAMES:")
print(df.columns.tolist())

# 2. Display first five records
print("\nFIRST FIVE RECORDS:")
print(df.head())

# 3. Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# 4. Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# 5. Display statistical information
print("\nSTATISTICAL SUMMARY:")
print(df.describe())
# 6. Check date column
print("\nDATE COLUMN:")
print(df["DATE"].head(20))

print("\nDATE DATA TYPE:")
print(df["DATE"].dtype)

print("\nDATE COLUMN SAMPLE:")
print(df["DATE"].tail(10))
# 7. Clean and convert date formats

# Preserve the original date values
df["Original_DATE"] = df["DATE"]

# Convert dates like 19-Jan-21
df["DATE"] = pd.to_datetime(
    df["Original_DATE"],
    format="%d-%b-%y",
    errors="coerce"
)

# Find dates that are still invalid
invalid_mask = df["DATE"].isna()

# Convert remaining dates like 10-04-2024
df.loc[invalid_mask, "DATE"] = pd.to_datetime(
    df.loc[invalid_mask, "Original_DATE"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Check the results
print("\nDATE CLEANING RESULTS:")
print("Total records:", len(df))
print("Valid dates:", df["DATE"].notna().sum())
print("Invalid dates:", df["DATE"].isna().sum())

# Display remaining invalid records
print("\nREMAINING INVALID DATES:")
print(df.loc[df["DATE"].isna(), ["Original_DATE"]])
# 8. Inspect the invalid date record

print("\nINVALID RECORD DETAILS:")

print(
    df.loc[
        df["DATE"].isna(),
        ["Original_DATE", "QUANTITIES_Kgs", "VALUE",
         "PFco_Code", "Total_values"]
    ]
)
# 9. Separate valid and invalid date records

valid_data = df.dropna(subset=["DATE"]).copy()

invalid_data = df[df["DATE"].isna()].copy()

print("\nFINAL DATASET CHECK:")
print("Original records:", len(df))
print("Valid date records:", len(valid_data))
print("Invalid date records:", len(invalid_data))

print("\nValid date data type:")
print(valid_data["DATE"].dtype)
import matplotlib.pyplot as plt

# Sort valid records by date
valid_data = valid_data.sort_values("DATE")

# Create a graph
plt.figure(figsize=(12, 5))

plt.plot(
    valid_data["DATE"],
    valid_data["QUANTITIES_Kgs"]
)

plt.title("Textile Quantity Over Time")
plt.xlabel("Date")
plt.ylabel("Quantity (Kgs)")

plt.xticks(rotation=45)
plt.tight_layout()

# Display graph
plt.show()
# 10. Monthly textile quantity analysis

# Group quantities by month
monthly_data = (
    valid_data
    .set_index("DATE")["QUANTITIES_Kgs"]
    .resample("ME")
    .sum()
)

# Display monthly quantities
print("\nMONTHLY TEXTILE QUANTITIES:")
print(monthly_data)

# Create monthly graph
plt.figure(figsize=(12, 5))

plt.plot(monthly_data.index, monthly_data.values, marker="o")

plt.title("Monthly Textile Quantity Trend")
plt.xlabel("Month")
plt.ylabel("Total Quantity (Kgs)")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.show()
# 11. Find highest and lowest quantity months

highest_month = monthly_data.idxmax()
lowest_month = monthly_data.idxmin()

print("\nHIGHEST QUANTITY MONTH:")
print("Month:", highest_month)
print("Quantity:", monthly_data.max(), "Kgs")

print("\nLOWEST QUANTITY MONTH:")
print("Month:", lowest_month)
print("Quantity:", monthly_data.min(), "Kgs")

print("\nAVERAGE MONTHLY QUANTITY:")
print(monthly_data.mean(), "Kgs")
# 12. Analyse quantity by PFco_Code

code_quantity = (
    valid_data.groupby("PFco_Code")["QUANTITIES_Kgs"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 CODES BY QUANTITY:")
print(code_quantity.head(10))

# Create a bar chart
plt.figure(figsize=(12, 6))

code_quantity.head(10).plot(kind="bar")

plt.title("Top 10 PFco Codes by Textile Quantity")
plt.xlabel("PFco Code")
plt.ylabel("Total Quantity (Kgs)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# 13. Save monthly analysis results

monthly_output = monthly_data.reset_index()

monthly_output.columns = [
    "Month",
    "Total_Quantity_Kgs"
]

monthly_output.to_csv(
    "outputs/monthly_quantity_analysis.csv",
    index=False
)

print("\nMonthly analysis saved successfully!")
# 14. Outlier analysis

# Calculate the first and third quartiles
Q1 = valid_data["QUANTITIES_Kgs"].quantile(0.25)
Q3 = valid_data["QUANTITIES_Kgs"].quantile(0.75)

# Calculate the Interquartile Range
IQR = Q3 - Q1

# Calculate the upper limit
upper_limit = Q3 + (1.5 * IQR)

# Identify unusually high quantities
outliers = valid_data[
    valid_data["QUANTITIES_Kgs"] > upper_limit
]

print("\nOUTLIER ANALYSIS:")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Upper Limit:", upper_limit)

print("\nNumber of unusual records:", len(outliers))

print("\nTOP 10 UNUSUALLY HIGH QUANTITIES:")
print(
    outliers.nlargest(10, "QUANTITIES_Kgs")[
        ["DATE", "QUANTITIES_Kgs", "VALUE", "PFco_Code"]
    ]
)
# 15. Investigate outliers by PFco_Code

outlier_summary = (
    outliers.groupby("PFco_Code")
    .agg(
        Outlier_Count=("QUANTITIES_Kgs", "count"),
        Total_Quantity=("QUANTITIES_Kgs", "sum"),
        Maximum_Quantity=("QUANTITIES_Kgs", "max")
    )
    .sort_values("Outlier_Count", ascending=False)
)

print("\nOUTLIER SUMMARY BY PFco CODE:")
print(outlier_summary.head(10))

# Check frequently occurring unusual quantities

print("\nMOST COMMON OUTLIER QUANTITIES:")
print(outliers["QUANTITIES_Kgs"].value_counts().head(10))