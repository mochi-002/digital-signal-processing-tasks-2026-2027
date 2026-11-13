from core.operations.arithmetic import normalize
from core.signal import Signal
import numpy as np
import matplotlib.pyplot as plt


def dft(signal: Signal, invers=False):
    """
    DFT
        - X[k] = sum_n x[n] * e^{-j 2π k n / N}
        - e^{jθ} = cos(θ) + j*sin(θ)
        - real_part = sum_n x[n] * cos(2π k n / N)
        - imag_part = -(sum_n x[n] * sin(2π k n / N))
    IDFT
        - x[n] = (1/N) * sum_k X[k] * e^{+j 2π k n / N}
        - e^{jθ} = cos(θ) + j*sin(θ)
        - real_part = (1/N) * sum_k X[k] * cos(2π k n / N)
        - imag_part = sum_n x[n] * sin(2π k n / N)
    """

    N = len(signal)
    if invers:
        values = signal.amplitudes * np.exp(1j * signal.phases.astype(float))
    else:
        values = signal.amplitudes
    sign = 1 if invers else -1

    out = []
    for k in range(N):
        total = 0j
        for n in range(N):
            theta = (2 * np.pi * k * n) / N
            total += values[n] * (np.cos(theta) + sign * 1j * np.sin(theta))
        if invers:
            total /= N
        out.append(total)

    if invers:
        out = [complex(round(v.real, 10), round(v.imag, 10)) for v in out]
        if all(v.imag == 0 for v in out):
            out = [v.real for v in out]
        samples = [[k, v] for k, v in enumerate(out)]

    else:
        out = np.array(out)
        amplitudes = np.abs(out)
        phases = np.angle(out)
        samples = [[k, float(amplitudes[k]), float(phases[k])] for k in range(N)]

    return Signal(
        samples=samples,
        periodic=signal.periodic,
        signal_type=0 if invers else 1,
    )


def display_frequency_domain(spectrum: Signal, fs: float):
    if not spectrum.signal_type:
        raise ValueError("Signal must be in the frequency domain.")

    N = len(spectrum)

    frequencies = spectrum.indices * fs / N

    amplitudes = spectrum.amplitudes
    max_amp = np.max(np.abs(amplitudes))

    normalized_amps = (
        np.abs(amplitudes) / max_amp
        if max_amp != 0
        else np.zeros_like(amplitudes, dtype=float)
    )

    # Plot frequency versus normalized amplitude
    plt.figure(figsize=(10, 5))
    plt.stem(frequencies, normalized_amps)
    plt.title("Frequency vs. Normalized Amplitude")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Normalized Amplitude")
    plt.grid()
    plt.show()

    # Plot frequency versus phase
    plt.figure(figsize=(10, 5))
    plt.stem(frequencies, spectrum.phases)
    plt.title("Frequency vs. Phase")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Phase (Radians)")
    plt.grid()
    plt.show()


def modify_signal_component(
    spectrum: Signal,
    frequency: int | float,
    amplitude: int | float | None = None,
    phase: int | float | None = None,
):
    if not spectrum.signal_type:
        raise ValueError("Signal must be in the frequency domain.")

    samples = spectrum.samples.copy()

    for sample in samples:
        if sample[0] == frequency:
            if amplitude is not None:
                sample[1] = amplitude
            if phase is not None:
                sample[2] = phase
            break

    opposite_frequency = (-frequency) % len(samples)
    if opposite_frequency != frequency:
        opposite = next(s for s in samples if s[0] == opposite_frequency)
        opposite[1] = sample[1]
        opposite[2] = -sample[2]

    return Signal(
        samples=samples,
        periodic=spectrum.periodic,
        signal_type=spectrum.signal_type,
    )


def get_dominant_frequencies(spectrum: Signal) -> list[int | float]:
    if spectrum.signal_type != True:
        raise ValueError("Signal must be in the frequency domain.")

    normalized = normalize(spectrum, type=1)
    dominant_frequencies = normalized.indices[normalized.amplitudes > 0.5]
    return dominant_frequencies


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


def idft(spectrum: Signal):
    return dft(spectrum, invers=True)
