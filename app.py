import streamlit as st
import pickle
import numpy as np

with open("house_price_model_xgr.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="House Price Prediction", layout="centered")

st.markdown("""
    <h2 style='text-align:center; color:#7A3E9D;'>House Price Prediction</h2>
    <p style='text-align:center; color:#444;'>Enter the house details below:</p>
""", unsafe_allow_html=True)

bedrooms = st.number_input("Bedrooms", min_value=0, step=1)
bathrooms = st.number_input("Bathrooms", min_value=0.0, step=0.5)
sqft_living = st.number_input("Sqft Living", min_value=0)
sqft_lot = st.number_input("Sqft Lot", min_value=0)
floors = st.number_input("Floors", min_value=0.0, step=0.5)
waterfront = st.selectbox("Waterfront", [0, 1])
view = st.number_input("View", min_value=0, max_value=4)
condition = st.number_input("Condition", min_value=1, max_value=5)
grade = st.number_input("Grade", min_value=1, max_value=13)
sqft_above = st.number_input("Sqft Above", min_value=0)
sqft_basement = st.number_input("Sqft Basement", min_value=0)
yr_built = st.number_input("Year Built", min_value=1800)
yr_renovated = st.number_input("Year Renovated", min_value=0)
lat_ = st.number_input("Latitude", format="%.6f")
long_ = st.number_input("Longitude", format="%.6f")
zipcode = st.number_input("Zipcode", min_value=0)
sqft_living15 = st.number_input("Sqft Living 15", min_value=0)
sqft_lot15 = st.number_input("Sqft Lot 15", min_value=0)

if st.button("Predict Price"):
    input_data = np.array([[bedrooms, bathrooms, sqft_living, sqft_lot, floors,
                            waterfront, view, condition, grade, sqft_above,
                            sqft_basement, yr_built, yr_renovated,
                            lat_, long_, zipcode, sqft_living15, sqft_lot15]])

    prediction = model.predict(input_data)[0]
    st.success(f"Estimated Price: ${round(prediction, 2)}")