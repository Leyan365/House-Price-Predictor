import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("🏠 House Price Prediction App")
st.divider()


st.write("This app uses machine learning to predict house prices based on selected features. "
         "Fill in the form below and click **Predict** to see the estimated price.")
st.divider()


bedrooms = st.number_input("Number of bedrooms", min_value=0, value=0)
bathrooms = st.number_input("Number of bathrooms", min_value=0, value=0)
living_area = st.number_input("Living Area (sq ft)", min_value=0, value=2000)
condition = st.number_input("Condition", min_value=0, value=3)
number_of_schools = st.number_input("Number of nearby schools", min_value=0, value=0)

st.divider()

#the Predict Button
x = [[bedrooms, bathrooms, living_area, condition, number_of_schools]]
predictbutton = st.button("Predict!")

if predictbutton:
    try:
        st.balloons()
        x_array = np.array(x)
        prediction = model.predict(x_array)[0]
        st.success(f"🏷️ Estimated House Price: ₹ {prediction:,.2f}")
    except Exception as e:
        st.error(f"⚠️ Error making prediction: {e}")
else:
    st.info("👆 Enter the inputs and click **Predict!** to get the result.")
