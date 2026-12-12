import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")
st.title("House Price Predictor")

MedInc = st.number_input("Median income (in 10k$)", 0.5, 15.0, 3.5)
HouseAge = st.number_input("House age", 1, 52, 20)
AveRooms = st.number_input("Average rooms", 1.0, 15.0, 5.0)
AveBedrms = st.number_input("Average bedrooms", 0.5, 5.0, 1.0)
Population = st.number_input("Population", 3, 35000, 1000)
AveOccup = st.number_input("Average occupancy", 1.0, 10.0, 3.0)
Latitude = st.number_input("Latitude", 32.0, 42.0, 34.0)
Longitude = st.number_input("Longitude", -124.0, -114.0, -118.0)

if st.button("Predict"):
    row = pd.DataFrame(
        [[MedInc, HouseAge, AveRooms, AveBedrms, Population, AveOccup, Latitude, Longitude]],
        columns=["MedInc","HouseAge","AveRooms","AveBedrms","Population","AveOccup","Latitude","Longitude"],
    )
    st.success(f"Predicted value: ${model.predict(row)[0]*100000:,.0f}")