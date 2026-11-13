from core.signal import Signal
import numpy as np


def smoothing(signal: Signal, points: int):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")

    if points <= 0 or points > len(signal):
        raise ValueError("Invalid number of points.")

    values = signal.amplitudes

    smoothed = []

    for i in range(len(values) - points + 1):
        window = values[i : i + points]
        average = np.mean(window)
        smoothed.append(average)

    samples = np.column_stack(
        (signal.indices[: -(points - 1)], np.round(smoothed, 3))
    ).tolist()

    return Signal(
        signal_type=False,
        periodic=signal.periodic,
        samples=samples,
    )


def sharping(signal: Signal):
    return first_derivative(signal), second_derivative(signal)


def first_derivative(signal: Signal):
    """
    First Derivative:
        Y(n) = x(n) - x(n - 1)
        - x(n)     : values[1:]
        - x(n - 1) : vlaues[:-1]
    """
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")

    values = signal.amplitudes
    result = values[1:] - values[:-1]
    samples = np.column_stack((signal.indices[1:], result)).tolist()

    return Signal(
        signal_type=False,
        periodic=signal.periodic,
        samples=samples,
    )


def second_derivative(signal: Signal):
    """
    Second Derivative:
        Y(n)= x(n + 1) - 2x(n) + x(n - 1)
        - x(n + 1) : values[2:]
        - 2 * x(n) : 2 * values[1:-1]
        - x(n - 1) : vlaues[:-1]
    """

    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")

    values = signal.amplitudes
    result = values[2:] - (2 * values[1:-1]) + values[:-2]
    samples = np.column_stack((signal.indices[1:-1], result)).tolist()

    return Signal(
        signal_type=False,
        periodic=signal.periodic,
        samples=samples,
    )


def shift_signal(signal: Signal, k: int, advance: bool = False):
    if advance:
        shifted_indices = [i - k for i in signal.indices]
    else:
        shifted_indices = [i + k for i in signal.indices]
    shifted_values = signal.amplitudes

    """
    x(-500)  = 1001
    x(500+500)
    x(n+500)
    indx     - [-500  , ...]
    shif+500 - [-1000 , ...]
    """

    samples = np.column_stack((shifted_indices, shifted_values)).tolist()

    return Signal(
        samples=samples,
        periodic=signal.periodic,
        signal_type=False,
    )


def fold_signal(signal: Signal):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")

    folded_signal = signal.amplitudes[::-1]
    folded_indecies = [-i for i in signal.indices[::-1]]

    samples = np.column_stack((folded_indecies, folded_signal)).tolist()
    return Signal(
        samples=samples,
        periodic=signal.periodic,
        signal_type=False,
    )


def remove_dc_component(signal: Signal):
    if signal.signal_type == True:
        samples = [sample for sample in signal.samples if sample[0] != 0]
    else:
        dc_component = np.mean(signal.amplitudes)
        values = np.round(signal.amplitudes - dc_component, 3)
        samples = np.column_stack((signal.indices, values)).tolist()

    return Signal(
        samples=samples,
        signal_type=signal.signal_type,
        periodic=signal.periodic,
    )


def convolution(x: Signal, h: Signal):
    """
    Indices:
        n_min = x_min + h_min
        n_max = x_max + h_max

    Amplitudes:
        y[n] = sum_k x[k] * h[n - k]
    """

    N = len(x)
    M = len(h)

    start = x.indices[0] + h.indices[0]
    end = x.indices[-1] + h.indices[-1]

    indices = np.arange(start, end + 1).tolist()
    result = [0] * (N + M - 1)

    for n in range(N + M - 1):
        for k in range(N):
            if 0 <= n - k < M:
                result[n] += x.amplitudes[k] * h.amplitudes[n - k]

    samples = np.column_stack((indices, result)).tolist()
    return Signal(
        samples=samples,
        signal_type=x.signal_type,
        periodic=x.periodic,
    )
