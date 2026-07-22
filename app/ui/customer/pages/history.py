import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("📜 My Tickets")

email = st.session_state.get(
    "customer_email",
    "customer@example.com"
)

history = requests.get(
    f"{API}/customer/history/{email}"
).json()

if not history:
    st.info("No previous tickets found.")
    st.stop()

for item in history:

    ticket_id = item["ticket_id"]
    subject = item.get("subject", "No Subject")
    status = item.get("status", "Unknown")
    created_at = item.get("created_at", "")

    with st.expander(
        f"🎫 #{ticket_id} | {subject} | {status}"
    ):

        st.caption(f"Created: {created_at}")

        conversation = requests.get(
            f"{API}/customer/conversation/{ticket_id}"
        ).json()

        for msg in conversation:
            with st.chat_message(msg["role"]):
                st.write(msg["message"])

        if st.button(
            "▶ Continue Conversation",
            key=f"continue_{ticket_id}"
        ):

            st.session_state.ticket_id = ticket_id
            st.session_state.messages = []
            st.session_state.loaded_ticket = None

            st.switch_page("pages/chat.py")