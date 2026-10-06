"""
Operations Menu UI.

Responsible only for rendering the operations menu and its controls.
"""

import streamlit as st

import helpers.operations as operations
import helpers.session as session


def render_parameter(parameter, menu, operation):
    """Render an input widget for an operation parameter."""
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


def render_operations_menu():
    """Render the operations menu."""
    with st.container(border=True, width="stretch"):
        st.subheader("Operations Menu")

        menu_col, operation_col, parameter_col, apply_col = st.columns(
            [1.5, 1.5, 2, 1],
            vertical_alignment="bottom",
        )

        with menu_col:
            menu = st.selectbox(
                "Menu",
                options=["Select...", *operations.get_menus()],
                key="operations_menu",
            )

        with operation_col:
            operation = None

            if menu != "Select...":
                operation = st.selectbox(
                    "Operation",
                    options=operations.get_operations(menu),
                    key=f"operations_{menu}",
                )

        with parameter_col:
            if operation:
                for parameter in operations.get_parameters(menu, operation):
                    render_parameter(
                        parameter,
                        menu,
                        operation,
                    )

        with apply_col:
            st.button(
                "Apply",
                type="primary",
                width="stretch",
                disabled=operation is None,
                key="apply_operation",
                on_click=operations.apply_operation,
                args=(menu, operation),
            )

        error = session.get_operation_error()

        if error:
            st.error(error)
