import streamlit as st
import requests
import os
from datetime import datetime


API_BASE = os.environ.get("API_BASE", "http://127.0.0.1:8000")

st.set_page_config(page_title="Family Scheduler (Hello)", layout="centered")
st.title("🏡 Family Scheduler — Hello World")

st.write("Checking API health at:", API_BASE)

# Health check
try:
    r = requests.get(f"{API_BASE}/health", timeout=3)
    r.raise_for_status()
    data = r.json()
    st.success(f"API is healthy ✅  → {data}")
except Exception as e:
    st.error(f"Could not reach API ❌\n\n{e}")
    st.info("Make sure the FastAPI server is running on port 8000.")

# ---- Add Member Form ----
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

# ---- Show Members ----
st.header("Family Members")
try:
    members = requests.get(f"{API_BASE}/members").json()
    if members:
        for m in members:
            st.write(f"👤 {m['name']} — {m['role']}")
    else:
        st.info("No family members added yet.")
except Exception as e:
    st.error(f"Could not load members: {e}")

# ---- Show Google Calendar Events ----
st.header("📅 Upcoming Google Calendar Events")
try:
    events = requests.get(f"{API_BASE}/calendar/upcoming").json()
    if events:
        # Sort events by start time
        from datetime import datetime, date, timedelta
        events = sorted(events, key=lambda ev: ev['start'])
        current_group = None

        for ev in events:
            try:
                start_dt = datetime.fromisoformat(ev['start'].replace("Z", "+00:00"))
                end_dt = datetime.fromisoformat(ev['end'].replace("Z", "+00:00"))
                event_day = start_dt.date()

                # Determine group header (Today / Tomorrow / Date)
                if event_day == date.today():
                    group_label = "Today"
                elif event_day == date.today() + timedelta(days=1):
                    group_label = "Tomorrow"
                else:
                    group_label = event_day.strftime("%A, %b %d")

                # Print a new header if day changed
                if current_group != group_label:
                    st.subheader(group_label)
                    current_group = group_label

                nice_time = f"{start_dt.strftime('%I:%M %p')} – {end_dt.strftime('%I:%M %p')}"
            except Exception:
                nice_time = f"{ev['start']} → {ev['end']}"

            st.write(f"**{ev['summary']}**")
            st.caption(nice_time)
    else:
        st.info("No upcoming events found.")
except Exception as e:
    st.error(f"Could not load calendar events: {e}")

