import streamlit as st

st.title("💪 BMI Calculator")
st.write("Find out your Body Mass Index in seconds.")
import streamlit as st

st.title("BMI Calculator")

weight = st.number_input("Weight (kg)", min_value=1.0, value=60.0)
height = st.number_input("Height (cm)", min_value=50.0, value=165.0)

if st.button("Calculate BMI"):
    bmi = weight / (height / 100) ** 2
    st.write(f"Your BMI: {bmi:.1f}")

    if bmi < 18.5:
        st.warning("Underweight")
    elif bmi < 25:
        st.success("Normal")
    elif bmi < 30:
        st.warning("Overweight")
    else:
        st.error("Obese")
        