"""
Helpers for managing and applying signal operations.
"""

import core.operations.arithmetic as arithmetic
import core.operations.quantization as quantization
import helpers.session as session

OPERATIONS = {
    "Arithmetic Operations": {
        "Addition": {
            "function": arithmetic.add_signals,
            # Negative values mean "at least".
            "signal_count": -2,
            "parameters": [],
        },
        "Subtraction": {
            "function": arithmetic.subtract_signals,
            "signal_count": -2,
            "parameters": [],
        },
        "Multiplication": {
            "function": arithmetic.multiply_signal,
            "signal_count": 1,
            "parameters": [
                {
                    "name": "constant",
                    "label": "Constant",
                    "type": "float",
                    "default": 1.0,
                },
            ],
        },
        "Squaring": {
            "function": arithmetic.square_signal,
            "signal_count": 1,
            "parameters": [],
        },
        "Normalization": {
            "function": arithmetic.normalize_signal,
            "signal_count": 1,
            "parameters": [
                {
                    "name": "type_of_normalization",
                    "label": "Normalization Range",
                    "type": "select",
                    "options": ["[-1, 1]", "[0, 1]"],
                    "default": 0,
                },
            ],
        },
        "Accumulation": {
            "function": arithmetic.accumulate_signal,
            "signal_count": 1,
            "parameters": [],
        },
    },
    "Quantization": {
        "Quantize by Bits": {
            "function": quantization.quantize_by_bits,
            "signal_count": 1,
            "parameters": [
                {"name": "bits", "label": "Bits", "type": "integer", "default": 3},
            ],
        },
        "Quantize by Levels": {
            "function": quantization.quantize_by_levels,
            "signal_count": 1,
            "parameters": [
                {"name": "levels", "label": "Levels", "type": "integer", "default": 4},
            ],
        },
    },
}


def get_menus():
    """Return the available operation menus."""
    return list(OPERATIONS.keys())


def get_operations(menu):
    """Return the operations available in a menu."""
    return list(OPERATIONS[menu].keys())


def get_parameters(menu, operation):
    """Return the parameters required by an operation."""
    return OPERATIONS[menu][operation]["parameters"]


def apply_operation(menu, operation):
    """Apply an operation to the currently selected signals."""

    operation_info = OPERATIONS[menu][operation]

    signals = session.get_selected_signals()

    if not validate_signal_count(
        signals,
        operation_info["signal_count"],
    ):
        return

    parameters = get_operation_parameters(
        menu,
        operation,
    )

    try:
        result = execute_operation(
            operation_info,
            signals,
            parameters,
        )
    except ValueError as error:
        session.set_operation_error(str(error))
        return
    except Exception:
        session.set_operation_error(
            "An unexpected error occurred while applying the operation."
        )
        return

    session.set_operation_error(None)

    if isinstance(result, dict):
        quantized = result["Quantized signal"]
        name = session.add_signal(quantized.name, quantized, select=True)
        session.set_quantization_result(name, result)
        session.set_display_mode("Overlay")
        return

    if not isinstance(result, list):
        result = [result]

    for signal in result:
        session.add_signal(
            signal.name,
            signal,
            select=False,
        )
    session.add_selected_signals(result)
    session.set_display_mode("Multi-Compare")


def validate_signal_count(signals, required):
    """Validate the number of signals required by an operation."""
    if required < 0:
        minimum = abs(required)

        if len(signals) < minimum:
            session.set_operation_error(
                f"This operation requires at least {minimum} signal(s)."
            )
            return False

    elif len(signals) != required:
        session.set_operation_error(
            f"This operation requires exactly {required} signal(s)."
        )
        return False

    return True


def get_operation_parameters(menu, operation):
    """Read operation parameter values from session state."""
    parameters = {}

    for parameter in get_parameters(menu, operation):
        name = parameter["name"]
        key = f"parameter_{menu}_{operation}_{name}"

        parameters[name] = session.get_state_value(key)

    return parameters


def execute_operation(operation_info, signals, parameters):
    """Execute the operation with the appropriate input format."""
    if operation_info["signal_count"] == 1:
        return operation_info["function"](
            signals[0],
            **parameters,
        )

    return operation_info["function"](
        signals,
        **parameters,
    )
