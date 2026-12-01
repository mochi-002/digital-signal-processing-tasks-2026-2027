import streamlit as st

from ui.state import init_state, apply_pending_selection, show_flash
from ui.sidebar import render_sidebar
from ui.viewer import render_viewer
from ui.panels import arithmetic, quantization, frequency, time_domain, correlation

st.set_page_config(
    page_title="Signal Processing Framework", page_icon="📈", layout="wide"
)

init_state()
apply_pending_selection()  # must run before any selection checkbox is created
render_sidebar()

st.title("Signal Processing Framework")
show_flash()

MENUS = {
    "Arithmetic Operations": arithmetic.render,
    "Quantization": quantization.render,
    "Frequency Domain": frequency.render,
    "Time Domain": time_domain.render,
    "Correlation": correlation.render,
}
menu = st.radio(
    "Menu", list(MENUS), horizontal=True, key="menu", label_visibility="collapsed"
)
MENUS[menu]()

st.divider()
render_viewer()
