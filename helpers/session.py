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


# Initialization
def init_session_state():
    """Initialize all shared session state values."""
    if "signals" not in st.session_state:
        st.session_state.signals = {}

    if "selected_signals" not in st.session_state:
        st.session_state.selected_signals = []

    if "upload_errors" not in st.session_state:
        st.session_state.upload_errors = []

    if "operation_error" not in st.session_state:
        st.session_state.operation_error = None

    if "pending_removal" not in st.session_state:
        st.session_state.pending_removal = []

    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0

    if "display_mode" not in st.session_state:
        st.session_state.display_mode = "Overlay"

    if "quantization_results" not in st.session_state:
        st.session_state.quantization_results = {}


# Getters
def get_signals():
    """Return all signals stored in the session state."""
    return st.session_state.signals


def get_selected_signal_names():
    """Return the names of the currently selected signals."""
    return st.session_state.selected_signals


def get_selected_signals():
    """Return the currently selected Signal objects."""
    return [
        st.session_state.signals[name]
        for name in st.session_state.selected_signals
        if name in st.session_state.signals
    ]


def get_upload_errors():
    """Return upload errors."""
    return st.session_state.upload_errors


def get_pending_removal():
    """Return signals pending removal."""
    return st.session_state.pending_removal


def get_uploader_key():
    """Return the current uploader key."""
    return st.session_state.uploader_key


def get_operation_error():
    """Return the current operation error."""
    return st.session_state.operation_error


def get_state_value(key):
    """Return a value from the session state."""
    return st.session_state[key]


def get_display_mode():
    """Return the current display mode."""
    return st.session_state.display_mode


def get_quantization_results():
    """Return all quantization results, keyed by quantized signal name."""
    return st.session_state.quantization_results


def get_quantization_result(name):
    """Return the quantization result of a signal, or None."""
    return st.session_state.quantization_results.get(name)


# Setters
def set_selected_signal_names(names):
    """Replace the currently selected signal names."""
    st.session_state.selected_signals = names


def set_selected_signals(signals):
    """Replace the currently selected signals."""
    st.session_state.selected_signals = [signal.name for signal in signals]


def set_upload_errors(errors):
    """Replace upload errors."""
    st.session_state.upload_errors = errors


def increment_uploader_key():
    """Increment the uploader key."""
    st.session_state.uploader_key += 1


def set_operation_error(error):
    """Set the current operation error."""
    st.session_state.operation_error = error


def set_display_mode(mode):
    """Set the current display mode."""
    st.session_state.display_mode = mode


def set_quantization_result(name, result):
    """Store the quantization result of a quantized signal."""
    st.session_state.quantization_results[name] = result


# Signal Management
def add_signal(name, signal, select):
    """
    Add a signal with a unique name.

    If the name already exists, a number is appended to make it unique.
    """
    original_name = name
    counter = 2

    while name in st.session_state.signals:
        name = f"{original_name}_{counter}"
        counter += 1

    signal.name = name
    st.session_state.signals[name] = signal

    if select:
        set_selected_signals([signal])

    return name


def remove_signals(names):
    """Remove signals by name and unselect them."""
    for name in names:
        st.session_state.signals.pop(name, None)
        st.session_state.quantization_results.pop(name, None)

    st.session_state.selected_signals = [
        name for name in st.session_state.selected_signals if name not in names
    ]


def add_selected_signals(signals):
    """Add signals to the current selection."""
    selected = get_selected_signal_names()

    new_names = [signal.name for signal in signals if signal.name not in selected]

    st.session_state.selected_signals = selected + new_names


# Removal Flow
def request_remove_signals():
    """Store the currently selected signals for removal confirmation."""
    st.session_state.pending_removal = st.session_state.selected_signals.copy()


def cancel_remove_signals():
    """Cancel the pending signal removal."""
    st.session_state.pending_removal = []


def confirm_remove_signals():
    """Remove the pending signals and clear the removal state."""
    names = st.session_state.pending_removal.copy()

    remove_signals(names)

    st.session_state.pending_removal = []


# errors
def add_upload_error(error):
    """Add an upload error."""
    st.session_state.upload_errors.append(error)
