"""
Main Page
- Entry point of the application: streamlit run app.py.
- Streamlit reruns this file from top to bottom on every interaction.
- Connects the application components without containing application logic.
- Responsible for:
    - Page configuration
    - Initializing shared session state
    - Rendering the sidebar
    - Rendering the operations menu
    - Rendering the selected signals
"""

import streamlit as st

import helpers.session as session
import ui.operations_menu as operations_menu
import ui.sidebar as sidebar
import ui.quantization as quantization

from ui.plots import render_signal

DEBUGGING_MODE = False

st.set_page_config(
    page_title="DSP Framework",
    layout="wide",
)

session.init_session_state()

sidebar.render_sidebar()
operations_menu.render_operations_menu()

if DEBUGGING_MODE:
    from ui.debug import render_debuger

    render_debuger()
else:
    render_signal(session.get_selected_signals())
    quantization.render_quantization_table()
