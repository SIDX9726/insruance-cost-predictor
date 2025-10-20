import streamlit as st
import pandas as pd
import joblib

# Load the saved model
model = joblib.load("insurance_model.pkl")

st.title("🏥 Medical Insurance Cost Predictor")

st.write("Enter the details below to predict the insurance cost.")

# Input fields
age = st.number_input("Age", min_value=0, max_value=100, value=25)
sex = st.selectbox("Sex", ("male", "female"))
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0)
children = st.number_input("Number of Children", min_value=0, max_value=10, value=0)
smoker = st.selectbox("Smoker", ("yes", "no"))
region = st.selectbox("Region", ("northeast", "northwest", "southeast", "southwest"))

# Convert inputs into dataframe (match model format)
input_df = pd.DataFrame({
    "age": [age],
    "sex": [1 if sex == "male" else 0],
    "bmi": [bmi],
    "children": [children],
    "smoker": [1 if smoker == "yes" else 0],
    "region": [1 if region == "northeast" else 0]  # adjust based on your dataset
})

if st.button("🔮 Predict"):
    pred = model.predict(input_df)
    st.success(f"Estimated Insurance Cost: ${pred[0]:.2f}")
