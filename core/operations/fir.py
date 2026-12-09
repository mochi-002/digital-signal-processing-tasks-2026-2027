import numpy as np
import math
import matplotlib.pyplot as plt
from core.operations.time_domain  import convolution

def normalize_freq(freq , fs):
    return [f/fs for f in freq]

def reg_window(N,n):
    return [1 for n_i in n]
def hanning_window(N,n):
    return [0.5 + (0.5 * math.cos((2*math.pi*n_i) /N)) for n_i in n]
def hamming_window(N,n):
    return [0.54 + (0.46 * math.cos((2*math.pi*n_i) /N)) for n_i in n]
def blackman_window(N,n):
    return [0.45 + (0.5* math.cos((2*math.pi*n_i)/ N-1)) + (0.8*math.cos((4*math.pi*n_i) / N-1)) for n_i in n]

def kind_of_window(stopband_attenaution):
    if stopband_attenaution <= 21:
        return "rectangular"
    elif stopband_attenaution <=41:
        return "hanning"
    elif stopband_attenaution <=53:
        return "hamming"
    elif stopband_attenaution <=74:
        return "blackman"
    else :
        raise ValueError("not valid stopband attrnaution")

def FIR_filter(filter_type , fc , fs , transition_band , stopband_attenuation):
    if filter_type == "Low pass":
        fc = [fc[0] + transition_band / 2]
    elif filter_type == "High pass":
        fc = [fc[0] - transition_band / 2]
    elif filter_type == "Band pass":
        fc = [fc[0] - transition_band / 2, fc[1] + transition_band / 2]
    elif filter_type == "Band stop":
        fc = [fc[0] + transition_band / 2, fc[1] - transition_band / 2]
    else:
        raise ValueError("Unknown filter type")
    fc = [f / fs for f in fc]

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
    nValues = np.arange(-(N // 2), N // 2 + 1)
    coefficients = np.zeros_like(nValues, dtype=float)
    if filter_type == "Low pass":
        coefficients[nValues == 0] = 2*fc[0]
        coefficients[nValues != 0] = 2*fc[0] * np.sin( 2 * math.pi *fc[0]*nValues[nValues!=0]) / (2 * np.pi *fc[0]*nValues[nValues!=0])  
    elif filter_type == "High pass":
        coefficients[nValues==0] = 1- 2*fc[0]
        coefficients[nValues!=0] = -2 *fc[0] * np.sin(2 * np.pi * fc[0] * nValues[nValues != 0]) / (2 * np.pi * fc[0] * nValues[nValues != 0])
    elif filter_type == "Band pass":
        coefficients[nValues == 0] = 2 * (fc[1] - fc[0])
    
        coefficients[nValues != 0] = (
                2 * fc[1] * np.sin(2 * np.pi * fc[1] * nValues[nValues != 0]) / (2 * np.pi * fc[1] * nValues[nValues != 0])
                - 2 * fc[0] * np.sin(2 * np.pi * fc[0] * nValues[nValues != 0]) / (2 * np.pi * fc[0] * nValues[nValues != 0])
        )

    elif filter_type == "Band stop":
        coefficients[nValues == 0] = 1 - 2 * (fc[1] - fc[0])

        coefficients[nValues != 0] = (
                2 * fc[0] * np.sin(2 * np.pi * fc[0] * nValues[nValues != 0]) / (2 * np.pi * fc[0] * nValues[nValues != 0])
                - 2 * fc[1] * np.sin(2 * np.pi * fc[1] * nValues[ nValues!= 0]) / (2 * np.pi * fc[1] * nValues[nValues != 0])
        )
    
    window_type = kind_of_window(stopband_attenuation)

    if window_type == "rectangular":
        window = reg_window(N, nValues)

    elif window_type == "hanning":
        window = hanning_window(N, nValues)

    elif window_type == "hamming":
        window = hamming_window(N, nValues)

    elif window_type == "blackman":
        window = blackman_window(N, nValues)

    coefficients = coefficients * np.array(window)
    return coefficients