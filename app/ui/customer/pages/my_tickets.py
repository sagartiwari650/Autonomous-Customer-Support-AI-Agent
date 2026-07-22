import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

email = st.session_state.get("customer_email", "")

st.title("🎫 My Tickets")

if not email:
    st.warning("Please enter your email in the Chat page.")
    st.stop()

response = requests.get(
    f"{BASE_URL}/customer/history/{email}"
)

tickets = response.json()

if not tickets:
    st.info("No tickets found.")
    st.stop()

for ticket in tickets:

    with st.container(border=True):

        st.write(f"### {ticket['subject']}")

        st.write(f"**Ticket ID:** {ticket['ticket_id']}")
        st.write(f"**Status:** {ticket['status']}")
        st.write(f"**Created:** {ticket['created_at']}")

        if st.button(
            "Open",
            key=ticket["ticket_id"]
        ):

            st.session_state.ticket_id = ticket["ticket_id"]

            st.switch_page(
                "pages/chat.py"
            )