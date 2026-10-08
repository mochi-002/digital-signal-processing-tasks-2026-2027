"""
Streamlit Sidebar

Responsible only for rendering:
- File uploads
- Loaded signals
- Signal selection
- Signal removal
"""

import streamlit as st

import helpers.session as session
import helpers.upload as upload


def render_sidebar():
    """Render the signal management sidebar."""
    with st.sidebar:
        st.title("DSP Framework")
        st.subheader("Signals")

        render_upload()

        st.divider()

        render_loaded_signals()

        st.divider()

        selected_signals = render_signal_selection()

        render_signal_removal()

        render_upload_errors()

        return selected_signals


def render_upload():
    """Render the signal file uploader."""
    uploaded_files = st.file_uploader(
        "Upload signal files",
        type=["txt"],
        accept_multiple_files=True,
        key=f"signal_uploader_{session.get_uploader_key()}",
    )

    if uploaded_files:
        upload.process_uploaded_files(uploaded_files)
        st.rerun()


def render_loaded_signals():
    """Render the list of loaded signals."""
    signals = session.get_signals()

    st.caption("Loaded Signals")

    if signals:
        for name in signals:
            st.write(f"• {name}")
    else:
        st.caption("No signals loaded.")


def render_signal_selection():
    """Render the signal selection control."""
    st.multiselect(
        "Select signals",
        options=list(session.get_signals().keys()),
        key="selected_signals",
    )

    return session.get_selected_signal_names()


def render_signal_removal():
    """Render signal removal controls and confirmation."""
    selected_signals = session.get_selected_signal_names()

    if selected_signals:
        st.button(
            "Remove Selected",
            on_click=session.request_remove_signals,
        )

    pending_removal = session.get_pending_removal()

    if pending_removal:
        st.warning(
            "The following signals will be removed:\n\n"
            + "\n".join(f"- {name}" for name in pending_removal)
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            st.button(
                "Confirm",
                type="primary",
                on_click=session.confirm_remove_signals,
            )

        with cancel_col:
            st.button(
                "Cancel",
                on_click=session.cancel_remove_signals,
            )


def render_upload_errors():
    """Render upload errors."""
    errors = session.get_upload_errors()

    if not errors:
        return

    st.divider()

    for error in errors:
        st.error(error)

    st.button(
        "Clear Errors",
        width="stretch",
        on_click=session.set_upload_errors,
        args=([],),
    )
