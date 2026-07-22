import streamlit as st

st.set_page_config(
    page_title="Manager Portal",
    page_icon="🧑‍💼",
    layout="wide"
)

pg = st.navigation([

    st.Page(
        "pages/approval.py",
        title="Pending Approvals"
    )

])

pg.run()