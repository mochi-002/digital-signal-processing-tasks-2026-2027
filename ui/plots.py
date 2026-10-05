"""
Signal Plotting
- Responsible for creating continuous and discrete signal plots.
- Does not modify signals or session state.
- Returns Matplotlib Figure objects that can be displayed by Streamlit.
"""

import numpy as np
import matplotlib.pyplot as plt
import streamlit as st


def signal_representation(signals):
    """
    Display discrete and continuous representations of the given signals.
    """
    fig, ax = plt.subplots(2, 1, figsize=(10, 10))

    for signal in signals:
        x = np.array(signal.indices)
        y = np.array(signal.values)

        # Discrete Representation
        ax[0].stem(x, y, label=signal.name)

        # Continuous Representation
        ax[1].plot(x, y, label=signal.name)

    ax[0].set_title("Discrete Signal Representation")
    ax[0].set_xlabel("X")
    ax[0].set_ylabel("Y")
    ax[0].grid(True)
    ax[0].legend()

    ax[1].axhline(0, linewidth=1)
    ax[1].set_title("Analog Signal Representation")
    ax[1].set_xlabel("X")
    ax[1].set_ylabel("Y")
    ax[1].grid(True)
    ax[1].legend()

    plt.tight_layout()
    st.pyplot(fig)
