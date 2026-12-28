
import pandas as pd
from pathlib import Path

# Step 1: Load the original dataset
data = pd.read_csv("dataset/raw/Textile_sales_data.csv")

print("Original Dataset Shape:", data.shape)

# Step 2: Convert dates into proper date format
date_format_1 = pd.to_datetime(
    data["DATE"],
    format="%d-%b-%y",
    errors="coerce"
)

date_format_2 = pd.to_datetime(
    data["DATE"],
    format="%d-%m-%Y",
    errors="coerce"
)

data["DATE"] = date_format_1.fillna(date_format_2)

# Step 3: Remove records with invalid dates
data = data.dropna(subset=["DATE"]).copy()

# Step 4: Ensure quantity is numeric
data["QUANTITIES_Kgs"] = pd.to_numeric(
    data["QUANTITIES_Kgs"],
    errors="coerce"
)

data = data.dropna(subset=["QUANTITIES_Kgs"])

# Step 5: Sort records by date
data = data.sort_values("DATE")

# Step 6: Aggregate daily transactions into monthly quantities
monthly_data = (
    data.set_index("DATE")["QUANTITIES_Kgs"]
    .resample("MS")
    .sum()
)

# Step 7: Create a monthly dataset
monthly_data = monthly_data.reset_index()

monthly_data.columns = [
    "Month",
    "Total_Quantity_Kgs"
]

# Step 8: Display results
print("\nMONTHLY DATASET:")
print(monthly_data.head(10))

print("\nMONTHLY DATASET SHAPE:")
print(monthly_data.shape)

print("\nMISSING MONTHS:")
print(
    monthly_data[
        monthly_data["Total_Quantity_Kgs"] == 0
    ]
)

# Step 9: Save processed dataset
output_path = Path("dataset/processed/monthly_textile_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

monthly_data.to_csv(output_path, index=False)

print("\nPreprocessing completed successfully!")
print("Saved to:", output_path)
