"""
Streamlit Sidebar
- The sidebar is a separate area that sits beside the main page.
- It stays visible while the main page scrolls, and it can be collapsed.
- Responsible for:
    - Uploading Files
    - Selecting Signals
    - Deleting Signals
"""

import os

import streamlit as st

from ui.state import add_signal, remove_signals
from core.signal_io import read_signal_from_text


def request_remove():
    """Prepare the currently selected signals for confirmation before deletion."""
    st.session_state.pending_removal = st.session_state.selected_signals.copy()


def confirm_remove():
    """Delete the queued signals from the session and clear the pending removal state."""
    names = st.session_state.pending_removal.copy()

    remove_signals(names)

    st.session_state.pending_removal = []


def cancel_remove():
    """Clear the pending removal state without deleting any signals."""
    st.session_state.pending_removal = []


def render_sidebar():
    """Render the signal management sidebar for uploads, selection, and deletion."""
    with st.sidebar:
        st.title("DSP Framework")
        st.subheader("Signals")

        uploaded_files = st.file_uploader(
            "Upload signal files",
            type=["txt"],
            accept_multiple_files=True,
            key=f"signal_uploader_{st.session_state.uploader_key}",
        )

        if uploaded_files:
            st.session_state.upload_errors = []

            for uploaded_file in uploaded_files:
                try:
                    content = uploaded_file.getvalue().decode("utf-8")

                    signal_name = os.path.splitext(uploaded_file.name)[0]

                    signal = read_signal_from_text(content, signal_name)

                    add_signal(
                        signal_name,
                        signal,
                    )

                except ValueError as error:
                    st.session_state.upload_errors.append(
                        f"Error processing {uploaded_file.name}: {error}"
                    )

            st.session_state.uploader_key += 1
            st.rerun()

        st.divider()

        st.caption("Loaded Signals")

        if st.session_state.signals:
            for name in st.session_state.signals:
                st.write(f"• {name}")
        else:
            st.caption("No signals loaded.")

        st.divider()

        st.multiselect(
            "Select signals",
            options=list(st.session_state.signals.keys()),
            key="selected_signals",
        )

        selected_signals = st.session_state.selected_signals

        if selected_signals:
            st.button(
                "Remove Selected",
                on_click=request_remove,
            )

        if st.session_state.pending_removal:
            st.warning(
                "The following signals will be removed:\n\n"
                + "\n".join(f"- {name}" for name in st.session_state.pending_removal)
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                st.button(
                    "Confirm",
                    type="primary",
                    on_click=confirm_remove,
                )

            with cancel_col:
                st.button(
                    "Cancel",
                    on_click=cancel_remove,
                )

        for error in st.session_state.upload_errors:
            st.error(error)

        return selected_signals
