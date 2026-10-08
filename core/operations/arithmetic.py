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
    # TODO: Make Required Functions
    """Subtract signals in order, sample by sample."""
    pass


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
    # TODO: Make Required Functions
    """Square every sample of a signal."""
    pass


def normalize_signal(signal):
    # TODO: Make Required Functions
    """Normalize a signal to the selected range."""
    pass


def accumulate_signal(signal):
    # TODO: Make Required Functions
    """Calculate the cumulative sum of a signal."""
    pass
