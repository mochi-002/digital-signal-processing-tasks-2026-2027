"""
Shared State
- Streamlit re-runs the whole script on every interaction, so anything that must
  survive between runs has to live in st.session_state.
- This is the only point of contact between the sidebar and the operations menu:
  they never call each other, they read and write the same state.
- Anything needed by more than one UI file belongs here.
- Responsible for:
    - Creating the state keys on the first run (signals, selection, error)
    - Giving every signal a unique name
    - Adding a new signal to the list and selecting it
"""

import streamlit as st


def init_state():
    """Initialize the shared state in st.session_state if it doesn't exist yet."""
    if "signals" not in st.session_state:
        # a dictionary mapping signal names to Signal objects to save all loaded signals
        st.session_state.signals = {}

    if "selected_signals" not in st.session_state:
        # a list of signal names that are currently selected in the sidebar
        st.session_state.selected_signals = []

    if "upload_errors" not in st.session_state:
        # a list of error messages from the last upload attempt, to show to the user
        st.session_state.upload_errors = []

    if "operation_error" not in st.session_state:
        # a string containing the last error message from the operations menu, to show to the user
        st.session_state.operation_error = None

    if "pending_removal" not in st.session_state:
        # a list of signal names that are pending removal, to show a confirmation dialog
        st.session_state.pending_removal = []

    if "uploader_key" not in st.session_state:
        # a key to force the file uploader to reset after each upload attempt
        st.session_state.uploader_key = 0


def add_signal(name, signal, selected=True):
    """
    Add a signal to the session state with a unique name.

    If the given name already exists, a number is added to the name
    to make it unique.
    """
    original_name = name
    counter = 2

    while name in st.session_state.signals:
        name = f"{original_name}_{counter}"
        counter += 1

    signal.name = name
    st.session_state.signals[name] = signal
    if selected:
        st.session_state.selected_signals.append(name)

    # print(f"Added signals: {st.session_state.selected_signals}")

    return name


def remove_signals(names):
    """Remove signals from the session state by name."""
    for name in names:
        st.session_state.signals.pop(name, None)

    st.session_state.selected_signals = [
        name for name in st.session_state.selected_signals if name not in names
    ]
