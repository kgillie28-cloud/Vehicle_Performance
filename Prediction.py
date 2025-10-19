import streamlit as st
import pickle
import numpy as np


st.title("Major Project")
st.header("Predictive Modelling Through Vehicle Performance Deep Dive")
st.write("For context, this project is based on an extensive vehicle performance dataset, therefore to draw insights from the real-world, please can you kindly fill in the below questions, for me to further analyze and draw patterns and trends.")

user_input = st.text_input("Enter your name:")
user_input = st.text("Select the below checkbox if you currenlty have a drivers license.")
user_input = st.checkbox ("I currently have a drivers license?")
years = st.slider("How long have you been driving?",0,30,5)
vehicle_brand = st.text_input("What vehicle brand do you drive?")

#Create a button to see if your vehicle sits within the Top 10 Recommened Brands
predict_clicked=st.button("Get the recommendation")

if predict_clicked==True:
    model=pickle.load(open("Vehicle_Performance/Model_Development/rf_model.pkl", 'rb'))

#Load the Top 10 Vehicle Brands
top10_brands = ['Maruti', 'Hyundai', 'Honda', 'Ford', 'Volkswagen', 'Renault', 'Tata', 'Skoda', 'Datsun', 'Mahindra']

#Once the user insserts their brand, it will either be "successful" or "Error"
if vehicle_brand in top10_brands:
        st.success(f"Your vehicle brand **{vehicle_brand}** is among the top 10 recommended brands!")
else:
        st.warning(f"Your vehicle brand **{vehicle_brand}** is not in the top 10.")
        reason = st.text_area("Could you tell us why you chose this brand?")
        if reason:
            st.info("Thanks for sharing your reason! Your feedback helps us improve our recommendations.")





