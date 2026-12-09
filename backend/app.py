from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal

import pandas as pd
import joblib
from pathlib import Path

# Get backend directory
BASE_DIR = Path(__file__).resolve().parent

# Model path 
MODEL_PATH = (
    BASE_DIR / "models" / "home_price_model.pkl"
)

# Load model package 
model_package = joblib.load(MODEL_PATH)

# Extract trained model 
model = model_package["model"]

# Extract feature names 
feature_columns = model_package["features"]

print("ML Model loaded successfully!")

# Create FASTAPI application 
app = FastAPI(
    title="House Price Prediction API",
    description="An API for predicting house prices based on various features.",
    version="1.0.0",
)

# Configure CORS to allow requests from the backend 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Allow all origins for simplicity; adjust as needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Validations 
class HouseDetails(BaseModel):
    area_sqft: float = Field(gt=0, le=10000, description="Area of the house in square feet")
    bedrooms: Literal[1, 2, 3, 4, 5] = Field(description="Number of bedrooms")
    bathrooms: Literal[1, 2, 3, 4] = Field(description="Number of bathrooms")
    age_years: int = Field(ge=0, le=100, description="Age of the house in years")
    location: Literal["Urban", "Suburban", "Rural"] = Field(description="Location of the house")
    parking: Literal[0, 1, 2, 3] = Field(description="Number of parking spaces")

# Home API 
@app.get("/")
def home():
    return {
        "message": "Welcome to the House Price Prediction."
    }


# Health check API 
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": True if model else False,
    }


# House Price Prediction API 
@app.post("/predict")
def predict_house_price(house: HouseDetails):

    input_data = pd.DataFrame([{
        "Area_sqft": house.area_sqft,
        "Bedrooms": house.bedrooms,
        "Bathrooms": house.bathrooms,
        "Age_years": house.age_years,
        "Location": house.location,
        "Parking": house.parking
    }])

    # Encode categorical data
    input_data = pd.get_dummies(
        input_data,
        columns=["Location"],
        dtype=int
    )

    # Match training columns and order
    input_data = input_data.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict
    prediction = model.predict(input_data)[0]

    return {
        "predicted_price": round(float(prediction), 2),
        "currency": "INR",
        "status": "success"
    }