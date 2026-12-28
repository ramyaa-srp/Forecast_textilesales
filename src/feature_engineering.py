
import pandas as pd

# Step 1: Load processed monthly dataset
data = pd.read_csv(
    "dataset/processed/monthly_textile_data.csv"
)

# Step 2: Convert Month into datetime
data["Month"] = pd.to_datetime(data["Month"])

# Step 3: Create time-based features
data["Year"] = data["Month"].dt.year
data["Month_Number"] = data["Month"].dt.month

# Step 4: Create lag features
data["Previous_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(1)
)

data["Previous_2_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(2)
)

data["Previous_3_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(3)
)

# Step 5: Remove rows without previous-month information
data = data.dropna().copy()

# Step 6: Display the new dataset
print("\nFEATURE ENGINEERING RESULTS:")
print(data.head(10))

print("\nNEW DATASET SHAPE:")
print(data.shape)

# Step 7: Save feature-engineered dataset
data.to_csv(
    "dataset/processed/textile_features.csv",
    index=False
)

print("\nFeature engineering completed successfully!")
