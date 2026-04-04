import streamlit as st
import requests
import os

st.set_page_config(page_title="NetGuard Dashboard", layout="wide")

st.title("🛡️ NetGuard Dashboard")

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")

st.write("Dashboard placeholder")
