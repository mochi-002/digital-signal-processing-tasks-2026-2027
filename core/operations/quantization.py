"""Signal quantization operations."""

from core.signal import Signal
import math


def quantize_signal(signal: Signal, n_b=None, L=None):
    """
    Quantize a signal using uniform quantization.

    Returns:
        dict:
            Quantized signal       : Signal
            Codes                  : Binary code of every sample
            Quantization error     : e_q(n) = x_q(n) - x(n)
            Encoded signal         :
            Interval indices       :
            Quantization step size : delta
    """
    if n_b is None and L is None:
        raise ValueError("Provide number of bits or number of levels")

    if L is not None:
        n_b = math.ceil(math.log2(L))
    else:
        L = 2**n_b

    values = signal.values
    indices = signal.indices

    min_val, max_val = min(values), max(values)
    delta = (max_val - min_val) / L

    quantized_values = []
    interval_indices = []
    codes = []
    errors = []

    for value in values:
        if delta == 0:
            level = 0
            midpoint = value
        else:
            level = math.floor((value - min_val) / delta)
            level = max(0, min(level, L - 1))
            lower = min_val + level * delta
            upper = min_val + (level + 1) * delta
            midpoint = (lower + upper) / 2

        quantized_values.append(round(midpoint, 10))
        interval_indices.append(level + 1)
        codes.append(format(level, f"0{n_b}b"))
        errors.append(midpoint - value)

    avg_power_err = sum(e**2 for e in errors) / len(errors)

    quantized_signal = Signal(
        samples=list(zip(indices, quantized_values)),
        name=f"quantize({signal.name})",
        signal_type="digital",
        is_periodic=signal.is_periodic,
    )

    encoded_signal = Signal(
        samples=list(zip(indices, interval_indices)),
        name=f"encode({signal.name})",
        signal_type="digital",
        is_periodic=signal.is_periodic,
    )

    return {
        "Quantized signal": quantized_signal,
        "Codes": codes,
        "Quantization error": errors,
        "Encoded signal": encoded_signal,
        "Interval indices": interval_indices,
        "Quantization step size": delta,
        "Average error power": avg_power_err,
    }


def quantize_by_bits(signal, bits):
    bits = int(bits)
    if bits < 1:
        raise ValueError("Bits must be at least 1.")
    return quantize_signal(signal, n_b=bits)


def quantize_by_levels(signal, levels):
    levels = int(levels)
    if levels < 2:
        raise ValueError("Levels must be at least 2.")
    return quantize_signal(signal, L=levels)
