"""Arithmetic operations for signal processing."""

import numpy as np

from core.signal import Signal


def add_signals(signals):
    """Add two or more signals together."""
    if len(signals) < 2:
        raise ValueError("At least two signals are required for addition.")

    # Create an array of zeros to store the sum of the signal values.
    result = np.zeros(len(signals[0]))

    # Add the values of each signal sample by sample.
    for signal in signals:
        result += np.array(signal.values)

    # Use the indices of the first signal for the result.
    indices = np.array(signals[0].indices)

    # Combine the indices and calculated values into [index, value] pairs.
    # Convert the NumPy array back to a regular Python list.
    samples = np.column_stack((indices, result)).tolist()

    return Signal(
        name=" + ".join(signal.name for signal in signals),
        signal_type=signals[0].signal_type,
        is_periodic=signals[0].is_periodic,
        samples=samples,
    )


def subtract_signals(signals):
    """Subtract signals in order, sample by sample."""
    if len(signals) < 2:
        raise ValueError("At least two signals are required for subtraction.")
        return None
    result_subtraction = np.array([sample[1] for sample in signals[0]])
    for signal in signals[1:]:
        result_subtraction = result_subtraction - np.array(
            [sample[1] for sample in signal]
        )
    index = np.array([sample[0] for sample in signals[0]])

    samples = list(zip(index, result_subtraction))

    return Signal(
        name=None,
        signal_type=None,
        is_periodic=None,
        samples=samples,
    )


def multiply_signal(signal, constant):
    """Multiply a signal by a constant."""
    # Keep each sample's index unchanged and multiply its value by the constant.
    result = [[sample[0], sample[1] * constant] for sample in signal.samples]

    return Signal(
        name=f"{signal.name} * {constant}",
        signal_type=signal.signal_type,
        is_periodic=signal.is_periodic,
        samples=result,
    )


def square_signal(signal):
    """Square every sample of a signal."""
    squared_sig = [(s[0], s[1] ** 2) for s in signal]
    return Signal(
        name=None,
        signal_type=None,
        is_periodic=None,
        samples=squared_sig,
    )


def normalize_signal(signal, type_of_normalization):
    """Normalize a signal to the selected range."""
    y_value = np.array([sample[1] for sample in signal])
    y_min = np.min(y_value)
    y_max = np.max(y_value)

    if type_of_normalization == "[-1, 1]":
        result_normalization = 2 * (y_value - y_min) / (y_max - y_min) - 1

    else:
        result_normalization = (y_value - y_min) / (y_max - y_min)
    index = np.array([sample[0] for sample in signal])

    samples = np.column_stack((index, result_normalization)).tolist()

    return Signal(
        name=None,
        signal_type=None,
        is_periodic=None,
        samples=samples,
    )


def accumulate_signal(signal):
    """Calculate the cumulative sum of a signal."""

    y_values = np.array([sample[1] for sample in signal])
    result_accumulation = np.cumsum(y_values)
    index = np.array([sample[0] for sample in signal])

    samples = np.column_stack((index, result_accumulation)).tolist()

    return Signal(
        name=None,
        signal_type=None,
        is_periodic=None,
        samples=samples,
    )
