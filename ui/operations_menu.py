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

OPERATIONS = {
    "Arithmetic Operations": {
        "Addition": {
            # TODO: Implement addition operation
            "function": None,
            "input": "at_least_two",
            "parameters": [],
        },
        "Multiplication": {
            # TODO: Implement multiplication operation
            "function": None,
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
            param_values = {}

            if operation:
                parameters = OPERATIONS[menu][operation]["parameters"]

                for parameter in parameters:
                    param_values[parameter["name"]] = render_parameter(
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
                # TODO: Add callback later.
                # on_click=apply_operation,
                # args=(menu, operation),
            )

        if st.session_state.operation_error:
            st.error(st.session_state.operation_error)

        return menu, operation, param_values, apply
