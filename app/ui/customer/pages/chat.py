import uuid

import streamlit as st

from app.ui.customer.api import send_message
import requests

col1, col2 = st.columns([8, 2])

with col1:
    st.title("🤖 Customer Support")

with col2:
    if st.button("➕ New Chat"):

        st.session_state.ticket_id = None

        st.session_state.messages = []

        st.rerun()


if "ticket_id" not in st.session_state:
    st.session_state.ticket_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []
    
if st.session_state.ticket_id is not None:

    current_ticket = st.session_state.ticket_id

    if st.session_state.get("loaded_ticket") != current_ticket:

        st.session_state.messages = []

        response = requests.get(
            f"http://127.0.0.1:8000/customer/conversation/{current_ticket}"
        )

        history = response.json()

        for row in history:

            st.session_state.messages.append(
                {
                    "role": row["role"],
                    "content": row["message"]
                }
            )

        st.session_state.loaded_ticket = current_ticket

with st.sidebar:

    st.header("Customer")

    name = st.text_input(
        "Name",
        value="Sagar"
    )

    email = st.text_input(
        "Email",
        value="tiwarisagar650@gmail.com"
    )
    
    # Save for other pages
    st.session_state.customer_name = name
    st.session_state.customer_email = email


for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])

uploaded_image = st.file_uploader(
    "📎 Attach Image (Optional)",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=False
)

if uploaded_image:

    st.image(
        uploaded_image,
        caption="Selected Image",
        width=250
    )

prompt = st.chat_input("Ask anything...")


if prompt:

    st.session_state.messages.append({

        "role": "user",

        "content": prompt

    })

    with st.chat_message("user"):
        st.write(prompt)

    response = send_message(
        ticket_id=st.session_state.ticket_id,
        name=name,
        email=email,
        message=prompt,
        image=uploaded_image
    )

    if "ticket_id" in response:
        st.session_state.ticket_id = response["ticket_id"]

    answer = response["response"]

    st.session_state.messages.append({

        "role": "assistant",

        "content": answer

    })

    with st.chat_message("assistant"):
        st.write(answer)