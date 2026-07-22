import streamlit as st

from api import edit_and_send

from api import (
    pending_reviews,
    conversation,
    approve
)

st.title("🧑‍💼 Pending Approvals")

# ----------------------------------------
# Load Pending Tickets
# ----------------------------------------

tickets = pending_reviews()

if len(tickets) == 0:

    st.success("No pending approvals.")

    st.stop()

# ----------------------------------------
# Select Ticket
# ----------------------------------------

selected = st.selectbox(

    "Select Ticket",

    tickets,

    format_func=lambda x:
        f"#{x['ticket_id']} | {x['subject']} | {x['customer_name']}"

)

ticket_id = selected["ticket_id"]

st.divider()

# ----------------------------------------
# Customer Details
# ----------------------------------------

st.subheader("Customer")

st.write(f"**Name:** {selected['customer_name']}")
st.write(f"**Email:** {selected['customer_email']}")
st.write(f"**Subject:** {selected['subject']}")
st.write(f"**Priority:** {selected['priority']}")

st.divider()

# ----------------------------------------
# Conversation
# ----------------------------------------

st.subheader("Conversation")

messages = conversation(ticket_id)

for msg in messages:

    if msg["role"] == "customer":

        st.chat_message("user").write(msg["message"])

    else:

        st.chat_message("assistant").write(msg["message"])

st.divider()

# ----------------------------------------
# AI Reply
# ----------------------------------------

st.subheader("AI Generated Reply")

reply = st.text_area(

    "Edit before sending",

    value=selected["ai_reply"],

    height=200

)

st.info(selected["reason"])

st.divider()

# ----------------------------------------
# Buttons
# ----------------------------------------

col1, col2 = st.columns(2)

with col1:

    if st.button("✅ Approve"):

        approve(ticket_id)

        st.success("Approved successfully.")

        st.rerun()

with col2:

    if st.button("✏ Edit & Send"):

        edit_and_send(

            ticket_id,

            reply

        )

        st.success("Reply sent successfully.")

        st.rerun()