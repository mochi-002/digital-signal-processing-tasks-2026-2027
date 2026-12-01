from core.signal import Signal
import numpy as np


def norm_cross_corr(x1: Signal, x2: Signal = None):
    """Compute energy-normalized circular cross-correlation of two signals."""
    x = x1.amplitudes
    y = x1.amplitudes if x2 is None else x2.amplitudes
    lx, ly = len(x), len(y)

    N = lx if lx == ly else lx + ly - 1

    dominator = np.sqrt(np.sum(x**2) * np.sum(y**2))
    if dominator == 0:
        raise ValueError("Signal energy is zero; cannot normalize.")

    px = np.pad(x, (0, N - lx))
    py = np.pad(y, (0, N - ly))

    values = []
    indexes = np.arange(N)

    for j in range(N):
        s = 0.0
        for n in range(N):
            s += px[n] * py[(n + j) % N]
        values.append(s / dominator)

    samples = np.column_stack((indexes, values)).tolist()
    return Signal(
        samples=samples,
        periodic=x1.periodic,
        signal_type=x1.signal_type,
    )


def time_delay(x1: Signal, x2: Signal, sampling_period: float) -> float:
    """Delay of x2 relative to x1, in seconds (positive = x2 is x1 delayed)."""
    corr = norm_cross_corr(x1, x2)
    lag = int(corr.indices[np.argmax(corr.amplitudes)])
    return lag * sampling_period
