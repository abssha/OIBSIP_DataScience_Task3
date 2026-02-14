import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load data
df = pd.read_csv("data/car data.csv")

# Drop unnecessary column
df = df.drop("Car_Name", axis=1)

# Feature engineering
df["Car_Age"] = 2024 - df["Year"]
df = df.drop("Year", axis=1)

# One-hot encoding
df = pd.get_dummies(df, drop_first=True)

# Split features and target
X = df.drop("Selling_Price", axis=1)
y = df["Selling_Price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Random Forest
rf = RandomForestRegressor(random_state=42)
rf.fit(X_train, y_train)

# Save model and columns
joblib.dump(rf, "model.pkl")
joblib.dump(X.columns.tolist(), "columns.pkl")

print("Model and columns saved successfully.")