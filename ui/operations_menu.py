"""
Operations Menu
- The menu is a bordered section at the top of the main page, above the plots.
- It is made of independent controls laid out side by side in columns.
- It only reads the selected signals and adds results back, it never loads files.
- Responsible for:
    - Choosing a menu (e.g. Arithmetic Operations)
    - Choosing an operation (e.g. Addition, Multiplication)
    - Collecting the operation's parameters (e.g. signals or a constant)
    - Applying the operation to the selected signals
    - Showing an error when the input is not valid
"""

import streamlit as st

from core.operations.arithmetic import add_signals, multiply_signal
from ui.state import add_signal

OPERATIONS = {
    "Arithmetic Operations": {
        "Addition": {
            "function": add_signals,
            "input": "at_least_two",
            "parameters": [],
        },
        "Multiplication": {
            "function": multiply_signal,
            "input": "one_signal",
            "parameters": [
                {
                    "name": "constant",
                    "label": "Constant",
                    "type": "float",
                    "default": 1.0,
                },
            ],
        },
    },
}


def render_parameter(parameter, menu, operation):
    """
    Render an input widget for an operation parameter.

    The widget value is stored automatically in session state
    using a key based on the menu, operation, and parameter name.
    """
    parameter_name = parameter["name"]
    parameter_type = parameter["type"]

    parameter_key = f"parameter_{menu}_{operation}_{parameter_name}"

    if parameter_type == "float":
        return st.number_input(
            parameter["label"],
            value=parameter["default"],
            step=0.1,
            key=parameter_key,
        )

    if parameter_type == "integer":
        return st.number_input(
            parameter["label"],
            value=parameter["default"],
            step=1,
            key=parameter_key,
        )

    if parameter_type == "select":
        return st.selectbox(
            parameter["label"],
            parameter["options"],
            index=parameter.get("default", 0),
            key=parameter_key,
        )

    raise ValueError(f"Unsupported parameter type: {parameter_type}")


def apply_operation(menu, operation):
    """
    Apply the selected operation to the selected signals.

    The selected signal names and parameter values are read from
    session state because this function runs as a button callback.
    """

    operation_data = OPERATIONS[menu]

    operation_info = operation_data[operation]

    # Get the selected signal names from the session state.
    selected_names = st.session_state.selected_signals

    # Convert the selected names into Signal objects.
    # Ignore names that no longer exist in the signals dictionary.
    signals = [
        st.session_state.signals[name]
        for name in selected_names
        if name in st.session_state.signals
    ]

    # check number of inputs for all operations
    if operation_info["input"] == "one_signal":
        if len(signals) != 1:
            st.session_state.operation_error = (
                "This operation requires exactly one signal."
            )
            return
    elif operation_info["input"] == "at_least_two":
        if len(signals) < 2:
            st.session_state.operation_error = (
                "This operation requires at least two signals."
            )
            return

    # read operation parameters from session state
    parameters = {}

    for parameter in operation_info["parameters"]:
        parameter_name = parameter["name"]

        parameter_key = f"parameter_{menu}_{operation}_{parameter_name}"

        parameters[parameter_name] = st.session_state[parameter_key]

    try:
        # Operations that work on one signal receive the Signal object directly.
        if operation_info["input"] == "one_signal":
            result = operation_info["function"](
                signals[0],
                **parameters,
            )
            # Operations that work on multiple signals receive a list of Signal objects.
        else:
            result = operation_info["function"](
                signals,
                **parameters,
            )
    except ValueError as error:
        # Show expected validation errors from the backend.
        st.session_state.operation_error = str(error)
        return
    except Exception:
        # Prevent unexpected errors from crashing the application.
        st.session_state.operation_error = (
            "An unexpected error occurred while applying the operation."
        )
        return

    # Clear any previous operation error after a successful operation.
    st.session_state.operation_error = None

    # Always handle the result as a list.
    results = result if isinstance(result, list) else [result]

    # Add each resulting Signal to the session state.
    for signal in results:
        add_signal(signal.name, signal, False)


def render_operations_menu():
    """Render the operations menu and its controls."""
    with st.container(border=True):
        st.subheader("Operations Menu")

        menu_col, operation_col, parameter_col, apply_col = st.columns(
            [1.5, 2, 2, 1],
            vertical_alignment="bottom",
        )

        with menu_col:
            menu = st.selectbox(
                "Menu",
                options=[
                    "Select...",
                    *OPERATIONS.keys(),
                ],
                key="operations_menu",
            )

        with operation_col:
            operation = None

            if menu in OPERATIONS:
                operations = list(OPERATIONS[menu].keys())

                operation = st.selectbox(
                    "Operation",
                    options=operations,
                    key=f"operations_{menu}",
                )

        with parameter_col:
            if operation:
                parameters = OPERATIONS[menu][operation]["parameters"]

                for parameter in parameters:
                    render_parameter(
                        parameter,
                        menu,
                        operation,
                    )

        with apply_col:
            apply = st.button(
                "Apply",
                type="primary",
                width="stretch",
                disabled=operation is None,
                key="apply_operation",
                on_click=apply_operation,
                args=(menu, operation),
            )

        if st.session_state.operation_error:
            st.error(st.session_state.operation_error)
