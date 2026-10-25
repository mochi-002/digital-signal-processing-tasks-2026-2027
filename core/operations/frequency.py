"""Frequency-domain operations: DFT / IDFT."""

from core.signal import Signal


def transform(signal: Signal, inverse=False):
    """
    DFT : X[k] = sum_n x[n] * e^{-j 2π k n / N}
    IDFT: x[n] = (1/N) * sum_k X[k] * e^{+j 2π k n / N}

    They differ only in the sign of the exponent and the 1/N scale.
    """

    pass
