import streamlit as st

st.title("BMI Calculator")

name = st.text_input("Enter your name")

unit = st.radio(
    "Select units",
    ("Pounds & Inches", "Kilograms & Centimeters")
)

if unit == "Pounds & Inches":
    weight = st.number_input("Enter your weight (pounds)", min_value=0.0)
    height = st.number_input("Enter your height (inches)", min_value=0.0)
else:
    weight_kg = st.number_input("Enter your weight (kg)", min_value=0.0)
    height_cm = st.number_input("Enter your height (cm)", min_value=0.0)

    weight = weight_kg * 2.20462
    height = height_cm * 0.393701

if st.button("Calculate BMI"):
    if height > 0 and weight > 0:
        BMI = (weight * 703) / (height * height)

        if BMI < 18.5:
            st.info(f"{name}, you are underweight.")
        elif BMI <= 24.9:
            st.success(f"{name}, you are normal weight.")
        elif BMI < 29.9:
            st.warning(f"{name}, you are overweight.")
        elif BMI < 34.9:
            st.warning(f"{name}, you are obese.")
        elif BMI < 39.9:
            st.error(f"{name}, you are severely obese.")
        else:
            st.error(f"{name}, you are morbidly obese.")
    else:
        st.error("Enter valid inputs!")
