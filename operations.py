import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import read_represent as rt

def addsignals(signals):
    if len(signals) < 2 :
        print("U must add at least 2 signals")
        return None
 
    result = np.zeros(len(signals[0]))
    for signal in signals:
        result += np.array([sample[1] for sample in signal])
    index = np.array([sample[0] for sample in signals[0]])
    return np.column_stack((index, result))

def multiplication(signal , const):
    result_of_mult = [(s[0] , s[1]*const) for s in signal]
    return result_of_mult

