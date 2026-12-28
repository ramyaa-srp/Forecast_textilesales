
import pandas as pd
from sklearn.linear_model import LinearRegression
from pathlib import Path

# Step 1: Load monthly textile data
data = pd.read_csv(
    "dataset/processed/monthly_textile_data.csv"
)

data["Month"] = pd.to_datetime(data["Month"])

# Step 2: Create features
data["Year"] = data["Month"].dt.year
data["Month_Number"] = data["Month"].dt.month

data["Previous_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(1)
)

data["Previous_2_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(2)
)

data["Previous_3_Month_Quantity"] = (
    data["Total_Quantity_Kgs"].shift(3)
)

data = data.dropna().copy()

# Step 3: Select features and target
features = [
    "Year",
    "Month_Number",
    "Previous_Month_Quantity",
    "Previous_2_Month_Quantity",
    "Previous_3_Month_Quantity"
]

X = data[features]
y = data["Total_Quantity_Kgs"]

# Step 4: Train Linear Regression using available data
model = LinearRegression()
model.fit(X, y)

print("Linear Regression model trained!")

# Step 5: Generate future monthly predictions
last_month = data["Month"].max()

future_predictions = []

history = list(data["Total_Quantity_Kgs"].values)

for i in range(1, 7):

    future_month = last_month + pd.DateOffset(months=i)

    input_features = pd.DataFrame([{
        "Year": future_month.year,
        "Month_Number": future_month.month,
        "Previous_Month_Quantity": history[-1],
        "Previous_2_Month_Quantity": history[-2],
        "Previous_3_Month_Quantity": history[-3]
    }])

    predicted_quantity = model.predict(input_features)[0]

    predicted_quantity = max(0, predicted_quantity)

    future_predictions.append({
        "Month": future_month,
        "Predicted_Quantity_Kgs": round(predicted_quantity, 2)
    })

    history.append(predicted_quantity)

# Step 6: Save future predictions
forecast_data = pd.DataFrame(future_predictions)

Path("outputs").mkdir(exist_ok=True)

forecast_data.to_csv(
    "outputs/future_textile_forecast.csv",
    index=False
)

print("\nFUTURE TEXTILE DEMAND FORECAST:")
print(forecast_data.to_string(index=False))

print("\nFuture forecast CSV saved successfully!")
