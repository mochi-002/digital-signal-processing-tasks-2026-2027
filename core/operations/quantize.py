from core.signal import Signal
import math
import numpy as np


def quantize(
    signal: Signal, num_bits: int | None = None, q_levels: int | None = None
) -> dict:

    if num_bits is not None:
        q_levels = 2**num_bits
    elif q_levels is not None:
        num_bits = math.ceil(math.log2(q_levels))
    else:
        raise ValueError("Provide num_bits or q_levels")

    values = signal.amplitudes.copy()

    min_val, max_val = np.min(values), np.max(values)
    delta = (max_val - min_val) / q_levels

    if delta == 0:
        levels = [0] * len(values)
        quantized = [float(v) for v in values]
    else:
        levels = [min(int((v - min_val) / delta), q_levels - 1) for v in values]
        quantized = [float(min_val + (k + 0.5) * delta) for k in levels]

    interval_indices = [k + 1 for k in levels]
    codes = [format(k, f"0{num_bits}b") for k in levels]
    errors = [q - v for q, v in zip(quantized, values)]
    avg_power_err = sum(e**2 for e in errors) / len(errors)

    return {
        "Quantized values": quantized,
        "Encoded values": codes,
        "Interval Indices": interval_indices,
        "Quantization error": errors,
        "Average error power": avg_power_err,
    }
