import streamlit as st
import requests
import os

API_BASE = os.environ.get("API_BASE", "http://127.0.0.1:8000")

st.set_page_config(page_title="Family Scheduler (Hello)", layout="centered")
st.title("🏡 Family Scheduler — Hello World")

st.write("Checking API health at:", API_BASE)

try:
    r = requests.get(f"{API_BASE}/health", timeout=3)
    r.raise_for_status()
    data = r.json()
    st.success(f"API is healthy ✅  → {data}")
except Exception as e:
    st.error(f"Could not reach API ❌\n\n{e}")
    st.info("Make sure the FastAPI server is running on port 8000.")

