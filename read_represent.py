import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
def readfile(file):
    file_lines = []
    samples = []

    for line in file.readlines():
        file_lines.append(line)

    signaltype = int(file_lines[0])
    periodic = int(file_lines[1])
    numberofSamples = int(file_lines[2])

    for i in range(3 , 3+numberofSamples):
        sample_data = list(map(float , file_lines[i].split()))
        samples.append(sample_data)

    return samples

def signalRepresentation(samples):
    x =  np.array([sam[0] for sam in samples])
    y =  np.array([sam[1] for sam in samples])

    fig, ax = plt.subplots(2, 1, figsize=(10, 10))


    # for Discrete Representation 
    ax[0].stem(x, y) # used for discrete signals only 
    ax[0].set_title("Discrete Signal Representation")
    ax[0].set_xlabel("X")
    ax[0].set_ylabel("Y")

    # for Analog Representation
    ax[1].plot(x, y)
    ax[1].axhline(0, color='black', linewidth=1)
    ax[1].set_title("Analog Signal Representation")
    ax[1].set_xlabel("X")
    ax[1].set_ylabel("Y")


    plt.tight_layout()
    st.pyplot(fig)