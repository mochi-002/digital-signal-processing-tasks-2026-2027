from signal import signal

from core.signal import Signal
import numpy as np


def add(signals: list[Signal]) -> Signal | str:
    if len(signals) < 2:
        return "Error: At least two signals are required for addition."

    for signal in signals:
        if signal.signal_type != signals[0].signal_type:
            return "Error: All signals must have the same type for addition."

    values = np.zeros(len(signals[0].amplitudes))
    for signal in signals:
        values += signal.amplitudes

    indices = signals[0].indices

    samples = np.column_stack((indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signals[0].signal_type,
        periodic=signals[0].periodic,
    )


def multiply(signal: Signal, scaler: int | float) -> Signal | str:
    if not isinstance(scaler, (int, float)):
        return "Error: Scaler must be an integer or float."

    values = signal.amplitudes * scaler
    indices = signal.indices

    samples = np.column_stack((indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signal.signal_type,
        periodic=signal.periodic,
    )


def subtract(signals: list[Signal]) -> Signal | str:
    if len(signals) < 2:
        return "Error: At least two signals are required for subtraction."

    for signal in signals:
        if signal.signal_type != signals[0].signal_type:
            return "Error: All signals must have the same type for subtraction."

    indices = signals[0].indices
    values = signals[0].amplitudes.copy()

    for signal in signals[1:]:
        values -= signal.amplitudes

    samples = np.column_stack((indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signals[0].signal_type,
        periodic=signals[0].periodic,
    )


def square(signal: Signal) -> Signal:
    values = signal.amplitudes**2
    indices = signal.indices

    samples = np.column_stack((indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signal.signal_type,
        periodic=signal.periodic,
    )


def normalize(signal: Signal, type: bool) -> Signal:
    """
    Signal Normalization:
        Signal normalization adjusts a signal's amplitude, range, or energy to a common standard scale
    """

    values = signal.amplitudes
    min_val = np.min(values)
    max_val = np.max(values)

    if type:
        # case 1: type = 1 - normalization to [0 , 1]
        values = (values - min_val) / (max_val - min_val)
    else:
        # case 2: type = 0 - normalization to [-1 , 1]
        values = 2 * (values - min_val) / (max_val - min_val) - 1

    samples = np.column_stack((signal.indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signal.signal_type,
        periodic=signal.periodic,
    )


def accumulate(signal: Signal) -> Signal:
    """
    Signal Accumulation:
        Signal accumulation computes the running (cumulative) sum of a signal's samples over time,
        where each output sample is the sum of the current input and all previous ones
    """

    values = np.cumsum(signal.amplitudes)
    samples = np.column_stack((signal.indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signal.signal_type,
        periodic=signal.periodic,
    )
