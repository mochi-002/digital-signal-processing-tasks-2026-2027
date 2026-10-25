"""Frequency-domain operations: DFT / IDFT."""

from core.signal import Signal
import numpy as np
import matplotlib.pyplot as plt

def transform(signal: Signal, inverse=False):
    """
    DFT : X[k] = sum_n x[n] * e^{-j 2π k n / N}
    IDFT: x[n] = (1/N) * sum_k X[k] * e^{+j 2π k n / N}

    They differ only in the sign of the exponent and the 1/N scale.
    """
    N = signal.samples
    final = []
    for k in range(N):
        real = 0 
        img = 0
        for n in range(N):
            angle = (2 * np.pi * n * k ) / N
            real += signal.values[n] * np.cos(angle)
            img += (signal.values[n] * np.sin(angle) if inverse else - signal.values[n] * np.sin(angle))
        if inverse:
            real /=N 
            img /=N
        x_k = real + img * 1j
        final.append(x_k)
        
    return final

def calculate_amplitude_and_phase(final):
    final_arr = np.asarray(final, dtype=complex)

    amplitude = np.abs(final_arr)
    max_amp = np.max(amplitude)
    new_amplitude = amplitude / max_amp
    phase = np.angle(final_arr)
    return new_amplitude , phase    


def plot_frequency_analysis(freqs, amplitude, phase):
  pass