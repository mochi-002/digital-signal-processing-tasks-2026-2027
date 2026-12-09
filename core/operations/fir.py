import numpy as np
import math
import matplotlib.pyplot as plt
from enum import Enum

from core.signal import Signal as Signal
from core.operations.time_domain import convolution


class WindowType(Enum):
    RECTANGULAR = "rectangular"
    HANNING = "hanning"
    HAMMING = "hamming"
    BLACKMAN = "blackman"


class FilterType(Enum):
    LOW = "low pass"
    HIGH = "high pass"
    BAND_PASS = "band pass"
    BAND_STOP = "band stop"


def normalize_freq(freq, fs: float) -> np.ndarray:
    return np.asarray(freq, dtype=float) / fs


def rectangular_window(n: np.ndarray) -> np.ndarray:
    return np.ones(len(n))


def hanning_window(N: int, n: np.ndarray) -> np.ndarray:
    return 0.5 + 0.5 * np.cos((2 * np.pi * n) / N)


def hamming_window(N: int, n: np.ndarray) -> np.ndarray:
    return 0.54 + 0.46 * np.cos((2 * np.pi * n) / N)


def blackman_window(N: int, n: np.ndarray) -> np.ndarray:
    return (
        0.42
        + 0.5 * np.cos((2 * np.pi * n) / (N - 1))
        + 0.08 * np.cos((4 * np.pi * n) / (N - 1))
    )


def kind_of_window(stopband_attenaution: int) -> WindowType:
    if stopband_attenaution <= 21:
        return WindowType.RECTANGULAR
    elif stopband_attenaution <= 44:
        return WindowType.HANNING
    elif stopband_attenaution <= 53:
        return WindowType.HAMMING
    elif stopband_attenaution <= 74:
        return WindowType.BLACKMAN
    else:
        raise ValueError("not valid stopband attrnaution")


"""
    Specification
        1. Sampling Frequency -> fs
        2. cut off frequency - case low and high pass filter -> fc
           f1 and f2 - case band pass and band stop filter
        3. Stop attenuation
        4. transition band
"""


def FIR_filter(
    filter_type,
    fc,
    fs,
    transition_band,
    stopband_attenuation,
):
    # Adjust cutoff frequency
    if filter_type == FilterType.LOW:
        fc = [fc[0] + transition_band / 2]
    elif filter_type == FilterType.HIGH:
        fc = [fc[0] - transition_band / 2]
    elif filter_type == FilterType.BAND_PASS:
        fc = [fc[0] - transition_band / 2, fc[1] + transition_band / 2]
    elif filter_type == FilterType.BAND_STOP:
        fc = [fc[0] + transition_band / 2, fc[1] - transition_band / 2]
    else:
        raise ValueError("Unknown filter type")

    # Nomalize frequencies
    fc = normalize_freq(fc, fs)

    # Calculate N
    trans_width = transition_band / fs

    if stopband_attenuation <= 21:
        N = int(np.ceil(0.9 / trans_width))
    elif stopband_attenuation <= 44:
        N = int(np.ceil(3.1 / trans_width))
    elif stopband_attenuation <= 53:
        N = int(np.ceil(3.3 / trans_width))
    elif stopband_attenuation <= 74:
        N = int(np.ceil(5.5 / trans_width))

    if N % 2 == 0:
        N += 1

    # Calculate ideal coefficients
    nValues = np.arange(-(N // 2), N // 2 + 1)
    coefficients = np.zeros_like(nValues, dtype=float)
    if filter_type == FilterType.LOW:
        coefficients[nValues == 0] = 2 * fc[0]
        coefficients[nValues != 0] = (
            2
            * fc[0]
            * np.sin(2 * math.pi * fc[0] * nValues[nValues != 0])
            / (2 * np.pi * fc[0] * nValues[nValues != 0])
        )
    elif filter_type == FilterType.HIGH:
        coefficients[nValues == 0] = 1 - 2 * fc[0]
        coefficients[nValues != 0] = (
            -2
            * fc[0]
            * np.sin(2 * np.pi * fc[0] * nValues[nValues != 0])
            / (2 * np.pi * fc[0] * nValues[nValues != 0])
        )
    elif filter_type == FilterType.BAND_PASS:
        coefficients[nValues == 0] = 2 * (fc[1] - fc[0])

        coefficients[nValues != 0] = 2 * fc[1] * np.sin(
            2 * np.pi * fc[1] * nValues[nValues != 0]
        ) / (2 * np.pi * fc[1] * nValues[nValues != 0]) - 2 * fc[0] * np.sin(
            2 * np.pi * fc[0] * nValues[nValues != 0]
        ) / (
            2 * np.pi * fc[0] * nValues[nValues != 0]
        )

    elif filter_type == FilterType.BAND_STOP:
        coefficients[nValues == 0] = 1 - 2 * (fc[1] - fc[0])

        coefficients[nValues != 0] = 2 * fc[0] * np.sin(
            2 * np.pi * fc[0] * nValues[nValues != 0]
        ) / (2 * np.pi * fc[0] * nValues[nValues != 0]) - 2 * fc[1] * np.sin(
            2 * np.pi * fc[1] * nValues[nValues != 0]
        ) / (
            2 * np.pi * fc[1] * nValues[nValues != 0]
        )

    # Select window
    selected_window = kind_of_window(stopband_attenuation)

    # Multiply by window
    if selected_window == WindowType.RECTANGULAR:
        window = retangle_window(nValues)

    elif selected_window == WindowType.HANNING:
        window = hanning_window(N, nValues)

    elif selected_window == WindowType.HAMMING:
        window = hamming_window(N, nValues)

    elif selected_window == WindowType.BLACKMAN:
        window = blackman_window(N, nValues)
    else:
        raise ValueError("Unknown window type")

    coefficients = coefficients * np.array(window)
    return coefficients


def design_filter(specifications: dict) -> Signal:
    filter_type = FilterType(specifications["filtertype"])

    fc = (
        [specifications["fc"]]
        if filter_type in (FilterType.LOW, FilterType.HIGH)
        else [specifications["f1"], specifications["f2"]]
    )

    coefficients = FIR_filter(
        filter_type=filter_type,
        fc=fc,
        fs=specifications["fs"],
        transition_band=specifications["transitionband"],
        stopband_attenuation=specifications["stopbandattenuation"],
    )

    indices = np.arange(-(len(coefficients) // 2), len(coefficients) // 2 + 1)
    samples = np.column_stack((indices, coefficients)).tolist()
    return Signal(
        samples=samples,
        signal_type=None,
        periodic=True,
    )


def apply_filter(signal: Signal, filter: Signal) -> Signal:
    return convolution(signal, filter)
