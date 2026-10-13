"""Arithmetic operations for signal processing."""

import numpy as np

from core.signal import Signal


def add_signals(signals: list[Signal]):
    """Add two or more signals together."""
    if len(signals) < 2:
        raise ValueError("At least two signals are required for addition.")

    # Add the values of each signal sample by sample.
    result = np.zeros(len(signals[0]))
    for signal in signals:
        result += np.array(signal.values)

    # Use the indices of the first signal for the result.
    indices = np.array(signals[0].indices)

    samples = np.column_stack((indices, result)).tolist()

    return Signal(
        samples=samples,
        name=" + ".join(signal.name for signal in signals),
        signal_type=signals[0].signal_type,
        is_periodic=signals[0].is_periodic,
    )


def subtract_signals(signals: list[Signal]):
    """Subtract signals in order, sample by sample."""
    if len(signals) < 2:
        raise ValueError("At least two signals are required for subtraction.")
        return None
    result_subtraction = np.array(signals[0].values)
    for signal in signals[1:]:
        result_subtraction = result_subtraction - np.array(signal.values)

    index = np.array(signals[0].indices)

    samples = list(zip(index, result_subtraction))

    return Signal(
        samples=samples,
        name=" - ".join(str(signal.name) for signal in signals),
        signal_type=signals[0].signal_type,
        is_periodic=signals[0].is_periodic,
    )


def multiply_signal(signal: Signal, constant):
    """
    Multiply a signal by a constant.

    Keep each sample's index unchanged and multiply its value by the constant.
    """
    # result = [[sample[0], sample[1] * constant] for sample in signal.samples]
    samples = [[index, value * constant] for index, value in signal.samples]

    return Signal(
        samples=samples,
        name=f"{signal.name} * {constant}",
        signal_type=signal.signal_type,
        is_periodic=signal.is_periodic,
    )


def square_signal(signal: Signal):
    """Square every sample of a signal."""
    # squared_sig = [(s[0], s[1] ** 2) for s in signal]
    samples = [[index, value**2] for index, value in signal.samples]
    return Signal(
        samples=samples,
        name=None,
        signal_type=None,
        is_periodic=None,
    )


def normalize_signal(signal: Signal, type_of_normalization):
    """Normalize a signal to the selected range."""
    y_value = np.array([sample[1] for sample in signal])
    y_min = np.min(y_value)
    y_max = np.max(y_value)

    if type_of_normalization == "[-1, 1]":
        result_normalization = 2 * (y_value - y_min) / (y_max - y_min) - 1

    else:
        result_normalization = (y_value - y_min) / (y_max - y_min)
    index = np.array(signal.indices)

    samples = np.column_stack((index, result_normalization)).tolist()

    return Signal(
        samples=samples,
        name=f"normalize({signal.name})",
        signal_type=signal.signal_type,
        is_periodic=signal.is_periodic,
    )


def accumulate_signal(signal: Signal):
    """Calculate the cumulative sum of a signal."""

    y_values = np.array(signal.values)
    result_accumulation = np.cumsum(y_values)
    index = np.array(signal.indices)

    samples = np.column_stack((index, result_accumulation)).tolist()

    return Signal(
        samples=samples,
        name=f"accumulate({signal.name})",
        signal_type=signal.signal_type,
        is_periodic=None,
    )
