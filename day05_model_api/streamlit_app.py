
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="California Housing Price Predictor",
    page_icon="🏡",
    layout="centered"
)

st.title("🏡 California Housing Price Predictor")
st.write("Enter district details to estimate the median house value.")

st.subheader("District Information")

col1, col2 = st.columns(2)

with col1:
    med_inc = st.number_input("Median Income", min_value=0.01, max_value=20.0, value=8.5)
    house_age = st.number_input("House Age", min_value=1.0, max_value=52.0, value=25.0)
    ave_rooms = st.number_input("Average Rooms", min_value=0.01, max_value=200.0, value=6.2)
    ave_bedrms = st.number_input("Average Bedrooms", min_value=0.01, max_value=50.0, value=1.1)

with col2:
    population = st.number_input("Population", min_value=0.0, max_value=40000.0, value=1200.0)
    ave_occup = st.number_input("Average Occupancy", min_value=0.01, max_value=1500.0, value=3.0)
    latitude = st.number_input("Latitude", min_value=32.0, max_value=42.0, value=34.05)
    longitude = st.number_input("Longitude", min_value=-125.0, max_value=-114.0, value=-118.25)

if st.button("Predict House Price", type="primary"):
    if ave_bedrms > ave_rooms:
        st.error("Average bedrooms cannot exceed average rooms.")
    else:
        payload = {
            "MedInc": med_inc,
            "HouseAge": house_age,
            "AveRooms": ave_rooms,
            "AveBedrms": ave_bedrms,
            "Population": population,
            "AveOccup": ave_occup,
            "Latitude": latitude,
            "Longitude": longitude
        }

        try:
            response = requests.post(API_URL, json=payload, timeout=30)
            response.raise_for_status()

            result = response.json()

            st.success("Prediction generated successfully!")
            st.metric(
                label="Estimated Median House Price",
                value=f"${result['predicted_price']:,.2f}"
            )
            st.caption(f"Currency: {result['currency']}")

        except requests.exceptions.RequestException as error:
            st.error(f"Could not connect to the prediction API: {error}")
