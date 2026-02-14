import joblib
import pandas as pd

# Load model and columns
model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")

print("Enter Car Details:")

try:
    present_price = float(input("Present Price (in lakhs): "))
    kms_driven = float(input("Kilometers Driven: "))
    owner = int(input("Number of Previous Owners (0/1/2/3): "))
    year = int(input("Manufacturing Year: "))
    fuel_type = input("Fuel Type (Petrol/Diesel/CNG): ")
    seller_type = input("Seller Type (Dealer/Individual): ")
    transmission = input("Transmission (Manual/Automatic): ")
except:
    print("Invalid input. Please enter correct values.")
    exit()

# Feature engineering
car_age = 2024 - year

# Create base dataframe
input_dict = {
    "Present_Price": present_price,
    "Kms_Driven": kms_driven,
    "Owner": owner,
    "Car_Age": car_age
}

# Add categorical placeholders
for col in columns:
    if col not in input_dict:
        input_dict[col] = 0

# Handle Fuel_Type
if f"Fuel_Type_{fuel_type}" in columns:
    input_dict[f"Fuel_Type_{fuel_type}"] = 1

# Handle Seller_Type
if f"Seller_Type_{seller_type}" in columns:
    input_dict[f"Seller_Type_{seller_type}"] = 1

# Handle Transmission
if f"Transmission_{transmission}" in columns:
    input_dict[f"Transmission_{transmission}"] = 1

# Convert to DataFrame
input_df = pd.DataFrame([input_dict])

# Reorder columns
input_df = input_df[columns]

# Predict
prediction = model.predict(input_df)

print("\nEstimated Selling Price: ₹", round(prediction[0], 2), "lakhs")