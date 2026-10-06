"""
Signal Plotting
- Responsible for creating continuous and discrete signal plots.
- Does not modify signals or session state.
- Returns Matplotlib Figure objects that can be displayed by Streamlit.
"""

import numpy as np
import streamlit as st
import matplotlib.pyplot as plt


def render_signal(signals):
    """
    Display discrete and continuous representations of the given signals.
    """
    if not signals:
        st.info("Select at least one signal.")
        return

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    discrete_ax, continuous_ax = axes

    for signal in signals:
        x = np.array(signal.indices)
        y = np.array(signal.values)

        # Discrete Representation
        discrete_ax.stem(x, y, label=signal.name)

        # Continuous Representation
        continuous_ax.plot(x, y, label=signal.name)

    discrete_ax.set_title("Discrete Signal Representation")
    discrete_ax.set_xlabel("X")
    discrete_ax.set_ylabel("Y")
    discrete_ax.grid(True)

    if discrete_ax.lines or discrete_ax.collections:
        discrete_ax.legend()

    continuous_ax.axhline(0, linewidth=1)
    continuous_ax.set_title("Continuous Signal Representation")
    continuous_ax.set_xlabel("X")
    continuous_ax.set_ylabel("Y")
    continuous_ax.grid(True)

    if continuous_ax.lines:
        continuous_ax.legend()

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
