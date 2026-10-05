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

from ui.sidebar import render_sidebar
from ui.operations_menu import render_operations_menu
from ui.state import init_state
from ui.plots import signal_representation
from core.helpers.debug import render_debuger

DEBUGGING_MODE = False

# st.set_page_config(
#     page_title="DSP Framework",
#     layout="wide",
# )

init_state()

render_sidebar()
render_operations_menu()


if DEBUGGING_MODE:
    render_debuger()
else:
    selected_signals = [
        st.session_state.signals[name]
        for name in st.session_state.selected_signals
        if name in st.session_state.signals
    ]

    signal_representation(selected_signals)
