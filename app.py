import streamlit as st
import pandas as pd
import joblib

package = joblib.load(
    "models/home_price_model.pkl"
)

model = package["model"]
feature_columns = package["features"]

# Application Configuration 
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")
st.write(
    "Enter house details to estimate its price."
)

# User inputs
area = st.number_input(
    "Area (sqft)",
    min_value=100,
    max_value=10000,
    value=1500
)

bedrooms = st.selectbox(
    "Bedrooms",
    [1, 2, 3, 4, 5]
)

bathrooms = st.selectbox(
    "Bathrooms",
    [1, 2, 3, 4]
)

age = st.number_input(
    "House Age (Years)",
    min_value=0,
    max_value=100,
    value=5
)

location = st.selectbox(
    "Location",
    ["Urban", "Suburban", "Rural"]
)

parking = st.selectbox(
    "Parking Spaces",
    [0, 1, 2, 3]
)

# Prediction button
if st.button("Predict House Price"):

    # Create input dataframe
    input_data = pd.DataFrame([{
        "Area_sqft": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Age_years": age,
        "Location": location,
        "Parking": parking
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

    # Display result
    st.success(
        f"Estimated House Price: ₹{prediction:.2f} Lakhs"
    )

    st.info(
        "This is a machine learning estimate "
        "based on the training dataset."
    )
