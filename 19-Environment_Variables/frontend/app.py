import streamlit as st
import requests

st.title("Sentiment Analysis App")

text = st.text_input("Enter your text")

if st.button("Predict"):

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        params={"text": text}
    )

    if response.status_code == 200:
        result = response.json()
        st.write("Message:", result["messages"])
        st.write("Input:", result["input"])
        st.success(result["prediction"])
    else:
        st.error("Something went wrong")