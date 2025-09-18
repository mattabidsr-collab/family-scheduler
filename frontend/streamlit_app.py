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

# New Section: Family Members
st.header("Family Members")

st.subheader("➕ Add a New Family Member")

with st.form("add_member_form"):
    new_name = st.text_input("Name")
    new_role = st.text_input("Role")
    submitted = st.form_submit_button("Add Member")
    if submitted and new_name and new_role:
        try:
            r = requests.post(f"{API_BASE}/members", params={"name": new_name, "role": new_role})
            r.raise_for_status()
            st.success(f"Added {new_name} as {new_role} ✅")
        except Exception as e:
            st.error(f"Failed to add member: {e}")


try:
    members = requests.get(f"{API_BASE}/members").json()
    if members:
        for m in members:
            st.write(f"👤 {m['name']} — {m['role']}")
    else:
        st.info("No family members added yet.")
except Exception as e:
    st.error(f"Could not load members: {e}")

