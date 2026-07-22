import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.title("👤 Customer Profile")

email = st.session_state.get("customer_email")

if not email:

    st.warning("Customer not found.")

    st.stop()

profile = requests.get(
    f"{API}/customer/profile/{email}"
).json()

if not profile:

    st.info("No tickets available.")

    st.stop()

st.subheader("Profile")

st.write("**Name:**", profile["name"])

st.write("**Email:**", profile["email"])

st.divider()

st.subheader("Statistics")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Tickets",
    profile["total"]
)

c2.metric(
    "Completed",
    profile["completed"]
)

c3.metric(
    "Pending",
    profile["pending"]
)

st.divider()

st.subheader("Last Activity")

st.info(profile["last_activity"])