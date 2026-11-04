import os

import streamlit as st

from ui import state
from ui.io_utils import parse_signal, to_txt

SIDEBAR_CSS = """
<style>
/* equal-width columns */
[data-testid="stSidebar"] [data-testid="stHorizontalBlock"] { gap: 0.5rem; }
[data-testid="stSidebar"] [data-testid="stColumn"] {
    flex: 1 1 0 !important;
    width: 50% !important;
    min-width: 0 !important;
}
/* wrappers around each button must not shrink to the label width */
[data-testid="stSidebar"] [data-testid="stElementContainer"]:has(button),
[data-testid="stSidebar"] [data-testid="stButton"],
[data-testid="stSidebar"] [data-testid="stDownloadButton"],
[data-testid="stSidebar"] .stButton,
[data-testid="stSidebar"] .stDownloadButton {
    width: 100% !important;
}
/* identical shape for every button */
[data-testid="stSidebar"] button[kind] {
    width: 100% !important;
    height: 2.5rem !important;
    min-height: 2.5rem !important;
    border-radius: 0.6rem;
    font-size: 0.85rem;
    font-weight: 500;
    white-space: nowrap;
    padding: 0 0.5rem;
    box-sizing: border-box;
}
[data-testid="stSidebar"] button[kind]:disabled { opacity: 0.45; }
[data-testid="stSidebar"] button[kind] p { white-space: nowrap; margin: 0; }
/* destructive actions: red hover (needs st-key-* classes, Streamlit >= ~1.39) */
[data-testid="stSidebar"] .st-key-btn_delete_sel button:hover:not(:disabled),
[data-testid="stSidebar"] .st-key-btn_delete_all button:hover:not(:disabled) {
    border-color: #e5484d;
    color: #e5484d;
}
</style>
"""


def _handle_uploads():
    ss = st.session_state
    files = st.file_uploader(
        "Load signal(s) from .txt",
        type=["txt"],
        accept_multiple_files=True,
        key=f"uploader_{ss.uploader_key}",
    )
    if not files:
        return
    new_ids, errors = [], []
    for f in files:
        try:
            sig = parse_signal(f.getvalue().decode("utf-8-sig"))
            new_ids.append(state.add_signal(sig, os.path.splitext(f.name)[0]).id)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{f.name}: {exc}")
    ss.uploader_key += 1  # resets the uploader so the same file can be loaded again
    if new_ids:
        ss.pending_select = new_ids
        ss.shown_ids = new_ids
        state.flash("success", f"Loaded {len(new_ids)} signal(s).")
    if errors:
        state.flash("error", "Could not read: " + " | ".join(errors))
    st.rerun()


def render_sidebar():
    ss = st.session_state
    with st.sidebar:
        st.header("Signal library")
        _handle_uploads()

        if not ss.signals:
            st.caption("The library is empty. Load a .txt file to start.")
        for e in ss.signals.values():
            kind = "spectrum" if e.is_freq else "time"
            st.checkbox(f"{e.name}  ·  {kind}, N={len(e.signal)}", key=f"sel_{e.id}")

        sel = state.selected_entries()
        st.caption(f"{len(sel)} of {len(ss.signals)} selected")

        st.markdown(SIDEBAR_CSS, unsafe_allow_html=True)
        no_sel = not sel

        # row 1: view
        a, b = st.columns(2)
        a.button(
            "Show selected",
            on_click=state.show_selected,
            disabled=no_sel,
            type="primary",
            key="btn_show",
        )
        b.button(
            "Clear view",
            on_click=state.clear_view,
            disabled=not ss.shown_ids,
            key="btn_clear_view",
        )
        # row 2: selection
        a, b = st.columns(2)
        a.button(
            "Select all",
            on_click=state.select_all,
            disabled=not ss.signals,
            key="btn_select_all",
        )
        b.button(
            "Clear selection",
            on_click=state.clear_selection,
            disabled=no_sel,
            key="btn_clear_sel",
        )
        # row 3: delete
        a, b = st.columns(2)
        a.button(
            "Delete selected",
            on_click=state.delete_selected,
            disabled=no_sel,
            key="btn_delete_sel",
        )
        b.button(
            "Delete all",
            on_click=state.delete_all,
            disabled=not ss.signals,
            key="btn_delete_all",
        )

        if len(sel) == 1:
            st.download_button(
                "Download as .txt",
                to_txt(sel[0].signal),
                file_name=f"{sel[0].name}.txt",
            )
