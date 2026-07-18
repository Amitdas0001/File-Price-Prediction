import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Flight Price Prediction",
    page_icon="✈",
    layout="centered"
)

st.title("✈ Flight Price Prediction")
st.write("Enter the flight details below to predict the ticket price.")

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("model.pkl")

# -----------------------------
# Load Dataset (for dropdowns)
# -----------------------------
df = pd.read_csv("flight.csv")
df.drop(columns=["Unnamed: 0", "flight"], inplace=True)

# -----------------------------
# User Inputs
# -----------------------------

airline = st.selectbox(
    "Airline",
    sorted(df["airline"].unique())
)

source_city = st.selectbox(
    "Source City",
    sorted(df["source_city"].unique())
)

departure_time = st.selectbox(
    "Departure Time",
    sorted(df["departure_time"].unique())
)

stops = st.selectbox(
    "Stops",
    sorted(df["stops"].unique())
)

arrival_time = st.selectbox(
    "Arrival Time",
    sorted(df["arrival_time"].unique())
)

destination_city = st.selectbox(
    "Destination City",
    sorted(df["destination_city"].unique())
)

travel_class = st.selectbox(
    "Class",
    sorted(df["class"].unique())
)

duration = st.number_input(
    "Duration (Hours)",
    min_value=0.0,
    value=2.5,
    step=0.1
)

days_left = st.number_input(
    "Days Left",
    min_value=1,
    value=10
)

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Price"):

    input_data = pd.DataFrame({
        "airline": [airline],
        "source_city": [source_city],
        "departure_time": [departure_time],
        "stops": [stops],
        "arrival_time": [arrival_time],
        "destination_city": [destination_city],
        "class": [travel_class],
        "duration": [duration],
        "days_left": [days_left]
    })

    prediction = model.predict(input_data)

    st.success(f"💰 Estimated Flight Price: ₹ {prediction[0]:,.2f}")