import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("🎫 Ticket Status")

thread_id = st.session_state.get("thread_id")

if thread_id is None:

    st.warning("No active conversation found.")

    st.stop()

st.info(f"Current Conversation: {thread_id}")

if st.button("Refresh Status"):

    response = requests.get(

        f"{API}/customer/status/{thread_id}"

    )

    data = response.json()

    if data["status"] == "Not Found":

        st.error("Ticket not found")

    else:

        if data["status"] == "Completed":

            st.success("🟢 Completed")

        elif data["status"] == "Waiting Human Approval":

            st.warning("🟡 Waiting Human Approval")

        else:

            st.info(data["status"])

        st.write("### Issue")

        st.write(data["issue"])

        st.write("### Priority")

        st.write(data["priority"])

        st.write("### Created")

        st.write(data["created_at"])