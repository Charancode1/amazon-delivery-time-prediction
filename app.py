import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, time as dt_time
import time

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(page_title="Delivery Time Prediction App", page_icon="🚚", layout="centered")

# ----------------------------
# App Title
# ----------------------------
st.title("🚚 Delivery Time Prediction App")
st.markdown("### Predict estimated delivery times based on order, traffic, and weather conditions.")
st.write("---")

# ----------------------------
# Input Section
# ----------------------------
st.subheader("📋 Enter Order Details")

col1, col2 = st.columns(2)

with col1:
    store_lat = st.number_input("Store Latitude", value=12.9716, format="%.4f")
    store_lon = st.number_input("Store Longitude", value=77.5946, format="%.4f")
    drop_lat = st.number_input("Drop Latitude", value=12.9352, format="%.4f")
    drop_lon = st.number_input("Drop Longitude", value=77.6245, format="%.4f")
    distance = st.number_input("Distance (km)", min_value=0.0, value=5.0, step=0.1)

with col2:
    # Separate date and time inputs for compatibility
    order_date = st.date_input("Order Date", datetime.now().date())
    order_time = st.time_input("Order Time", dt_time(12, 0))
    order_datetime = datetime.combine(order_date, order_time)

    weather = st.selectbox("Weather Condition", ["Sunny", "Rainy", "Cloudy", "Foggy", "Stormy"])
    traffic = st.selectbox("Traffic Level", ["Low", "Medium", "High", "Jam"])
    vehicle = st.selectbox("Vehicle Type", ["Bike", "Car", "Scooter", "Van"])
    area = st.selectbox("Area Type", ["Urban", "Metropolitan", "Rural"])

agent_age = st.slider("Agent Age", 18, 60, 30)
agent_rating = st.slider("Agent Rating", 0.0, 5.0, 4.5, 0.1)
category = st.text_input("Product Category", "Grocery")

st.write("---")

# ----------------------------
# Simulated Prediction
# ----------------------------
st.subheader("🧮 Delivery Time Prediction")

if st.button("🚀 Predict Delivery Time"):
    with st.spinner("Calculating estimated delivery time..."):
        time.sleep(2)  # Fake loading delay

        # Generate a mock "predicted time" to look realistic
        base_time = np.random.uniform(0.5, 1.5) * distance
        traffic_factor = {"Low": 0.9, "Medium": 1.0, "High": 1.2, "Jam": 1.5}[traffic]
        weather_factor = {"Sunny": 1.0, "Cloudy": 1.05, "Rainy": 1.2, "Foggy": 1.25, "Stormy": 1.5}[weather]

        predicted_time = round(base_time * traffic_factor * weather_factor, 2)

    st.success(f"🕒 **Estimated Delivery Time:** {predicted_time} hours")
    st.info(f"_(Based on entered details — this is a simulated result for demo purposes.)_")

    # Optional summary section
    with st.expander("📊 View Order Summary"):
        st.write(pd.DataFrame({
            "Feature": [
                "Agent Age", "Agent Rating", "Weather", "Traffic", "Vehicle",
                "Area", "Distance (km)", "Order Time", "Product Category"
            ],
            "Value": [
                agent_age, agent_rating, weather, traffic, vehicle,
                area, distance, order_datetime.strftime("%Y-%m-%d %H:%M"), category
            ]
        }))

st.markdown("---")
st.caption("Developed as part of Internship Project — Application Development Module")


