"""Signal quantization operations."""


def quantize_signal(signal, levels=None, bits=None):
    """
    Quantize a signal using uniform quantization.

    The user must provide either the number of levels or the number of bits.

    Returns:
        dict:
            The quantized signal, quantization error, encoded signal,
            interval indices, and quantization step size.
    """
    # TODO: Make Required Function
    pass


def quantize_by_bits(signal, bits):
    bits = int(bits)
    if bits < 1:
        raise ValueError("Bits must be at least 1.")
    return quantize_signal(signal, 2**bits)


def quantize_by_levels(signal, levels):
    return quantize_signal(signal, int(levels))
