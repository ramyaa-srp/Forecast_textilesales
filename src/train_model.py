
import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# --------------------------------------------------
# STEP 1: LOAD FEATURE-ENGINEERED DATASET
# --------------------------------------------------

data = pd.read_csv(
    "dataset/processed/textile_features.csv"
)

data["Month"] = pd.to_datetime(data["Month"])

# --------------------------------------------------
# STEP 2: SELECT FEATURES AND TARGET
# --------------------------------------------------

features = [
    "Year",
    "Month_Number",
    "Previous_Month_Quantity",
    "Previous_2_Month_Quantity",
    "Previous_3_Month_Quantity"
]

X = data[features]
y = data["Total_Quantity_Kgs"]

# --------------------------------------------------
# STEP 3: CHRONOLOGICAL TRAIN-TEST SPLIT
# --------------------------------------------------

split_index = int(len(data) * 0.7)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

test_months = data.iloc[split_index:]["Month"]

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# --------------------------------------------------
# STEP 4: TRAIN RANDOM FOREST
# --------------------------------------------------

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

print("\nRandom Forest training completed!")

# --------------------------------------------------
# STEP 5: TRAIN LINEAR REGRESSION
# --------------------------------------------------

linear_model = LinearRegression()

linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)

print("Linear Regression training completed!")

# --------------------------------------------------
# STEP 6: PREVIOUS MONTH BASELINE
# --------------------------------------------------

baseline_predictions = X_test[
    "Previous_Month_Quantity"
].values

# --------------------------------------------------
# STEP 7: SEASONAL NAIVE FORECAST
# --------------------------------------------------

monthly_data = pd.read_csv(
    "dataset/processed/monthly_textile_data.csv"
)

monthly_data["Month"] = pd.to_datetime(
    monthly_data["Month"]
)

monthly_lookup = monthly_data.set_index(
    "Month"
)["Total_Quantity_Kgs"]

seasonal_predictions = test_months.map(
    lambda month: monthly_lookup.get(
        month - pd.DateOffset(years=1)
    )
).values

if pd.isna(seasonal_predictions).any():
    raise ValueError(
        "Some seasonal forecasts are missing. "
        "Check whether previous-year data is available."
    )

# --------------------------------------------------
# STEP 8: CALCULATE MODEL METRICS
# --------------------------------------------------

def calculate_metrics(actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    r2 = r2_score(actual, predicted)

    return mae, rmse, r2


models = {
    "Random Forest": rf_predictions,
    "Linear Regression": linear_predictions,
    "Previous Month": baseline_predictions,
    "Seasonal Naive": seasonal_predictions
}

comparison_rows = []

print("\nMODEL PERFORMANCE COMPARISON:")

for model_name, predictions in models.items():

    mae, rmse, r2 = calculate_metrics(
        y_test, predictions
    )

    comparison_rows.append({
        "Model": model_name,
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "R2_Score": round(r2, 4)
    })

    print(f"\n{model_name}")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))

# --------------------------------------------------
# STEP 9: SAVE MODEL COMPARISON CSV
# --------------------------------------------------

Path("outputs").mkdir(exist_ok=True)

comparison_results = pd.DataFrame(comparison_rows)

comparison_results.to_csv(
    "outputs/model_comparison.csv",
    index=False
)

print("\nModel comparison CSV saved successfully!")

# --------------------------------------------------
# STEP 10: SAVE ACTUAL VS PREDICTED CSV
# --------------------------------------------------

prediction_results = pd.DataFrame({

    "Month": test_months.values,

    "Actual_Quantity": y_test.values,

    "Random_Forest_Prediction": rf_predictions,
    "Predicted_Quantity": rf_predictions,

    "Linear_Regression_Prediction": linear_predictions,

    "Previous_Month_Forecast": baseline_predictions,

    "Seasonal_Naive_Forecast": seasonal_predictions

})

prediction_results.to_csv(
    "outputs/actual_vs_predicted.csv",
    index=False
)

print("\nActual vs Predicted CSV saved successfully!")

print("\nACTUAL VS PREDICTED RESULTS:")

print(
    prediction_results.round(2).to_string(index=False)
)

# --------------------------------------------------
# STEP 11: SAVE TRAINED MODELS
# --------------------------------------------------

Path("models").mkdir(exist_ok=True)

joblib.dump(
    rf_model,
    "models/random_forest_model.pkl"
)

joblib.dump(
    linear_model,
    "models/linear_regression_model.pkl"
)

print("\nBoth trained models saved successfully!")

print("\nMODEL TRAINING AND EVALUATION COMPLETED!")
