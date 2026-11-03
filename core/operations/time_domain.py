from core.signal import Signal
import numpy as np


def smoothing(signal: Signal, points: int):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")

    if points <= 0 or points > len(signal):
        raise ValueError("Invalid number of points.")
    pass


def first_derivative(signal: Signal):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")
    pass


def second_derivative(signal: Signal):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")
    pass


def shift_signal(signal: Signal, k: int, advance: bool = False):
    if advance:
        shifted_indices = [i-k for i in signal.indices]
    else:
        shifted_indices = [i+k for i in signal.indices]
    shifted_samples = signal.samples

    return shifted_indices , shifted_samples


def fold_signal(signal: Signal):
    if signal.signal_type:
        raise ValueError("Signal must be in time domain.")
    
    folded_signal = signal.samples[::-1]
    folded_indecies = [-i for i in signal.indices[::-1]]

    return folded_indecies , folded_signal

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
