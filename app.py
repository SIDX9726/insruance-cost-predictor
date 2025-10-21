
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
