**Car Price Prediction using Machine Learning**

## Objective
To build a machine learning model that predicts the selling price of a used car based on various features such as present price, car age, fuel type, transmission, and kilometers driven.

## Dataset Overview
*The dataset contains 301 records with the following features:*
- Present_Price
- Selling_Price (Target Variable)
- Kms_Driven
- Year
- Fuel_Type
- Seller_Type
- Transmission
- Owner

## Steps Performed
Data Loading and Inspection
Dropped high-cardinality feature (Car_Name)
*Feature Engineering:*
Created Car_Age from Year
One-Hot Encoding for categorical variables
Train-Test Split (80-20)
*Model Training:*
Linear Regression (Baseline)
Random Forest Regressor
*Model Evaluation using:*
MAE
RMSE
R² Score
Feature Importance Analysis
Saved trained model for prediction

## Model Performance
*Linear Regression*
- R² Score: 0.85
- RMSE: 1.86 lakhs

*Random Forest Regressor*
- R² Score: 0.96
- RMSE: 0.97 lakhs

Random Forest significantly outperformed Linear Regression, explaining approximately 96% of variance in car prices.

## Key Insights
1. Present_Price is the most influential feature in determining selling price.
2. Car age negatively impacts resale value.
3. Transmission type and fuel type also contribute to pricing.
4. Random Forest effectively captures non-linear relationships in the dataset.

## Tools & Technologies
Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Joblib
VS Code

## LinkedIn Post 
https://www.linkedin.com/feed/update/urn:li:ugcPost:7428389221045817344/