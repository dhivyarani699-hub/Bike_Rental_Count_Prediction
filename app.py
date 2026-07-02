import streamlit as st
import pickle
import pandas as pd

# Load Model
model = pickle.load(open("bike_model.pkl", "rb"))

st.set_page_config(page_title="Bike Rental Count Prediction", page_icon="🚲")

st.title("🚲 Bike Rental Count Prediction")
st.write("Enter the details below to predict the number of bike rentals.")

# Input Fields
season = st.selectbox("Season", [1, 2, 3, 4])
yr = st.selectbox("Year", [0, 1], help="0 = 2011, 1 = 2012")
mnth = st.slider("Month", 1, 12, 1)
holiday = st.selectbox("Holiday", [0, 1])
weekday = st.slider("Weekday", 0, 6, 0)
workingday = st.selectbox("Working Day", [0, 1])
weathersit = st.selectbox("Weather Situation", [1, 2, 3])
temp = st.slider("Temperature (Normalized)", 0.0, 1.0, 0.5)
atemp = st.slider("Feels Like Temperature (Normalized)", 0.0, 1.0, 0.5)
hum = st.slider("Humidity (Normalized)", 0.0, 1.0, 0.5)
windspeed = st.slider("Wind Speed (Normalized)", 0.0, 1.0, 0.2)

# Prediction
if st.button("Predict Bike Rentals"):

    input_data = pd.DataFrame({
        "season": [season],
        "yr": [yr],
        "mnth": [mnth],
        "holiday": [holiday],
        "weekday": [weekday],
        "workingday": [workingday],
        "weathersit": [weathersit],
        "temp": [temp],
        "atemp": [atemp],
        "hum": [hum],
        "windspeed": [windspeed]
    })

    prediction = model.predict(input_data)

    st.success(f"🚴 Predicted Bike Rental Count: {prediction[0]:.2f}")
    
