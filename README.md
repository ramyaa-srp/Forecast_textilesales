# Textile Business Forecasting and Analytics Using Machine Learning and Power BI

## Project Overview

Textile Business Forecasting and Analytics is a data-driven project that combines Python-based machine learning with Microsoft Power BI to analyze historical textile sales and forecast future demand.

The project processes historical textile sales records, performs data preprocessing and feature engineering, trains machine learning models, and evaluates their forecasting performance. The generated predictions and evaluation results are then integrated into Power BI to develop an interactive business analytics dashboard.

The dashboard helps users understand historical demand trends, compare forecasting methods, visualize future demand estimates, and obtain insights that can support textile business planning.

## Objectives

- Analyze historical textile sales data.
- Clean and preprocess the raw dataset.
- Aggregate sales quantities into monthly demand records.
- Perform feature engineering using previous months' demand.
- Develop machine learning models for textile demand forecasting.
- Compare forecasting methods using evaluation metrics.
- Generate future demand predictions.
- Develop an interactive Power BI dashboard.
- Provide business insights to support demand and inventory planning.

## Technologies Used

| Technology / Library | Purpose |
|---|---|
| Python | Data processing and machine learning |
| Pandas | Data loading, cleaning and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model evaluation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Saving and loading trained models |
| XGBoost | Additional machine learning library |
| Statsmodels | Statistical and time-series analysis support | 
| Microsoft Power BI | Business intelligence and dashboard development |
| Git and GitHub | Version control and project hosting |

## Dataset Description

The project uses a historical textile sales dataset containing 21,041 records and five original columns.

**Original dataset columns:**

- `DATE` – Date of the sales record.
- `QUANTITIES_Kgs` – Textile quantity recorded in kilograms.
- `VALUE` – Original value field.
- `PFco_Code` – Identifier/code.
- `Total_values` – Total value field.

**Dataset details:**

- Historical period: January 2021 to July 2024.
- Original records: 21,041.
- Monthly aggregated records: 43.
- Feature-engineered records: 40.
- Forecast target: Monthly textile quantity in kilograms.

One invalid date was excluded during date-based preprocessing. The raw dataset was retained separately.

## Project Architecture

The project follows this workflow:

1. **Dataset Collection:** Load the historical textile sales dataset.
2. **Data Preprocessing:** Handle date formats, invalid dates and numeric data.
3. **Monthly Aggregation:** Calculate total textile demand for each month.
4. **Feature Engineering:** Create year, month and previous-month demand features.
5. **Model Training:** Train Random Forest and Linear Regression models.
6. **Model Evaluation:** Compare machine learning models with Previous Month and Seasonal Naive forecasting baselines.
7. **Future Prediction:** Generate six-month demand forecasts.
8. **CSV Generation:** Export processed data, predictions and model metrics.
9. **Power BI Integration:** Import CSV outputs and build interactive visualizations.
10. **Business Insights:** Interpret demand trends and forecasting results.

## Machine Learning Algorithms

### 1. Random Forest Regression

Random Forest is an ensemble learning algorithm that combines multiple decision trees to generate predictions. It can capture nonlinear relationships between input features and textile demand.

### 2. Linear Regression

Linear Regression predicts textile demand by learning a linear relationship between input features and the target variable.

### 3. Previous Month Forecast

This baseline forecasting method assumes that the next month's demand will be equal to the previous month's actual demand.

### 4. Seasonal Naive Forecast

This baseline method uses the actual demand from the same month in the previous year as the forecast.

## Model Evaluation Metrics

The forecasting methods are evaluated using:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted demand.
- **Root Mean Squared Error (RMSE):** Measures prediction error while giving greater weight to larger errors.
- **R² Score:** Measures how well the predictions explain variations in actual demand.

Lower MAE and RMSE generally indicate smaller prediction errors. An R² score closer to 1 indicates a better fit.

## Model Performance Results

The following results were obtained using a chronological training and testing split.

| Forecasting Method | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Random Forest | 24063.64 | 33344.42 | -0.2798 |
| Linear Regression | 21945.01 | 28178.65 | 0.0860 |
| Previous Month | 22729.35 | 24955.85 | 0.2831 |
| Seasonal Naive | 29476.69 | 39059.68 | -0.7561 |

**Key observations:**

- Linear Regression achieved the lowest MAE.
- Previous Month Forecast achieved the lowest RMSE.
- Previous Month Forecast achieved the highest R² Score.
- The simple Previous Month baseline outperformed the machine learning models on some evaluation metrics.

## Future Demand Forecasting

The Linear Regression model was trained using all available feature-engineered records to generate six-month recursive forecasts.

| Forecast Month | Predicted Quantity (kg) |
|---|---:|
| August 2024 | 157854.82 |
| September 2024 | 163394.14 |
| October 2024 | 158181.51 |
| November 2024 | 153213.51 |
| December 2024 | 152679.10 |
| January 2025 | 157926.71 |

These predictions demonstrate the forecasting workflow using the available historical dataset.

## Power BI Dashboard

The generated CSV files are imported into Microsoft Power BI to develop an interactive textile business analytics dashboard.

**Dashboard visualizations include:**

1. Monthly Textile Demand Trends – Historical monthly demand analysis.
2. Future Textile Demand Forecast – Six-month predicted demand.
3. Actual vs Predicted Demand – Comparison of actual demand and forecasting methods.
4. Model Performance Comparison – MAE.
5. Model Performance Comparison – RMSE.
6. Model Performance Comparison – R² Score.
7. KPI Cards – Total quantity, average monthly demand, highest monthly demand and lowest monthly demand.
8. Business Insights – Demand analysis, model performance and inventory planning observations.

## Project Folder Structure

```text
Textile_Analysis/
│
├── dataset/
│   ├── raw/
│   │   └── Textile_sales_data.csv
│   │
│   └── processed/
│       ├── monthly_textile_data.csv
│       └── textile_features.csv
│
├── notebooks/
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   ├── predict.py
│   └── evaluate.py
│
├── models/
│   ├── random_forest_model.pkl
│   └── linear_regression_model.pkl
│
├── outputs/
│   ├── monthly_quantity_analysis.csv
│   ├── model_comparison.csv
│   ├── actual_vs_predicted.csv
│   └── future_textile_forecast.csv
│
├── powerbi/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Visual Studio Code.
- Microsoft Power BI Desktop.
- Git (optional, for version control).

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd Textile_Analysis
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run Data Preprocessing

```bash
python src/preprocessing.py
```

### Step 6: Perform Feature Engineering

```bash
python src/feature_engineering.py
```

### Step 7: Train and Evaluate the Models

```bash
python src/train_model.py
```

### Step 8: Generate Future Demand Predictions

```bash
python src/predict.py
```

### Step 9: Open the Power BI Dashboard

1. Open Microsoft Power BI Desktop.
2. Import the generated CSV files from the `outputs` folder.
3. Create the required charts and KPI cards.
4. Save the dashboard as a `.pbix` file.

## Business Applications

The project demonstrates how forecasting and business intelligence can support:

- Textile demand analysis.
- Inventory planning.
- Production planning.
- Raw material purchasing decisions.
- Historical sales performance analysis.
- Data-driven business strategies.

## Limitations

- The available dataset contains only 43 monthly observations after aggregation.
- The dataset ends in July 2024.
- The generated future forecasts cover August 2024 to January 2025 and are not current demand estimates.
- Forecasting accuracy is limited by the available historical data.
- Additional variables such as inventory, market prices, product categories and seasonal events could improve future forecasting.
- The simple forecasting baseline performed better than the machine learning models on some evaluation metrics.

## Future Enhancements

- Integrate updated textile sales datasets.
- Include inventory and product-level information.
- Experiment with XGBoost and dedicated time-series forecasting models.
- Improve forecasting through additional historical observations and time-series validation.
- Automate CSV generation and Power BI data refresh.
- Develop more advanced interactive business analytics.

## Conclusion

The Textile Business Forecasting and Analytics project demonstrates the integration of Python, machine learning and Microsoft Power BI for textile demand analysis.

By processing historical sales data, developing forecasting models, evaluating their performance and visualizing the results, the project provides a practical approach to understanding textile demand patterns.

The interactive dashboard presents historical trends, demand forecasts, model comparisons and business insights that can support inventory planning and production-related decisions.

---

**Project Domain:** Machine Learning, Data Analytics and Business Intelligence

**Tools:** Python, Scikit-learn, Pandas, NumPy and Microsoft Power BI