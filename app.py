# ==========================================
# Import Libraries
# ==========================================

import streamlit as st
import requests


# ==========================================
# App Title
# ==========================================

st.title("🏥 AI Medical Assistant")

st.write(
    "Enter your symptoms below"
)


# ==========================================
# User Input
# ==========================================

symptoms = st.text_area(
    "Describe your symptoms"
)


# ==========================================
# Ask Button
# ==========================================

if st.button("Get Suggestions"):


    # Validation

    if symptoms.strip() == "":

        st.warning(
            "Please enter symptoms"
        )

    else:

        # API Call

        response = requests.post(
            "http://127.0.0.1:8000/medical-assistant",
            json={
                "symptoms": symptoms
            }
        )


        # Response Display

        result = response.json()

        st.markdown(
            result["response"]
        )