"""
Main Page
- The entry point of the application, started with: streamlit run app.py
- Streamlit runs this file from top to bottom on every interaction.
- It contains no application logic of its own, it only connects the UI parts.
- Responsible for:
    - Page configuration
    - Showing the application title
    - Initializing the shared session state
    - Rendering the sidebar
    - Rendering the operations menu
"""

import streamlit as st

from ui.state import init_state
from ui.sidebar import render_sidebar
from ui.operations_menu import render_operations_menu


st.set_page_config(
    page_title="DSP Framework",
    layout="wide",
)


init_state()

render_sidebar()
render_operations_menu()