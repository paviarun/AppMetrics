
import requests
import streamlit as st

backend_url = "http://localhost:8000/apps/metrics"

st.title("App Rating Analyzer")

url = st.text_input("Enter the App review page URL")

if st.button("Get Ratings"):
    response = requests.post(backend_url, json={"url": url})
    if response.status_code == 200:
        data = response.json()["data"]
        st.json(data)

