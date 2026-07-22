import sys
from pathlib import Path

# Project root
ROOT = Path(__file__).resolve().parents[3]

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    
import streamlit as st

st.set_page_config(
    page_title="Customer Support AI",
    page_icon="🤖",
    layout="wide",
)

pages = {
    "Customer": [
        st.Page(
            "pages/chat.py",
            title="Chat",
            icon="💬",
        ),
        st.Page(

            "pages/status.py",

            title="Ticket Status",

            icon="🎫"

        ),
        st.Page(
            "pages/history.py",
            title="History",
            icon="📜",
        ),
        st.Page(
            "pages/profile.py",
            title="Profile",
            icon="👤",
        ),
        st.Page(
            "pages/settings.py",
            title="Settings",
            icon="⚙️",
        ),
  

    ]
}

pg = st.navigation(pages)

pg.run()