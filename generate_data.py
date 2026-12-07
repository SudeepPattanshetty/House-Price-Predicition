
import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

# Generate house features
area = np.random.randint(500, 4000, n)
bedrooms = np.random.randint(1, 6, n)
bathrooms = np.random.randint(1, 5, n)
age = np.random.randint(0, 31, n)

location = np.random.choice(
    ["Urban", "Suburban", "Rural"],
    n
)

parking = np.random.randint(0, 4, n)

# Location price contribution
location_price = {
    "Urban": 20,
    "Suburban": 12,
    "Rural": 5
}

location_value = np.array([
    location_price[x] for x in location
])

# Generate target price
price = (
    area * 0.025
    + bedrooms * 3
    + bathrooms * 2
    + location_value
    + parking * 1.5
    - age * 0.5
    + np.random.normal(0, 8, n)
)

# Ensure positive prices
price = np.maximum(price, 10)

# Create DataFrame
df = pd.DataFrame({
    "Area_sqft": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Age_years": age,
    "Location": location,
    "Parking": parking,
    "Price_lakhs": price
})

# Save dataset
df.to_csv("data/house_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
print("Dataset shape:", df.shape)