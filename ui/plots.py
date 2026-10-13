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
    """Render the selected signals."""
    if not signals:
        st.info("Select at least one signal.")
        return

    mode_col, option_col = st.columns([2, 1])

    with mode_col:
        display_mode = st.radio(
            "Display Mode",
            ["Overlay", "Compare", "Multi-Compare"],
            horizontal=True,
            key="display_mode",
        )

    display_option = "Both"

    with option_col:
        if display_mode == "Multi-Compare":
            display_option = st.selectbox(
                "Representation",
                ["Both", "Discrete", "Continuous"],
                key="display_representation",
            )

    if display_mode == "Compare":
        render_comparison(signals)

    elif display_mode == "Multi-Compare":
        render_multi_comparison(
            signals,
            display_option,
        )

    else:
        render_overlay(signals)


def render_overlay(signals):
    """Render all signals on the same plots."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # same as discrete_ax = ax[0], continuous_ax = ax[1]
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
    discrete_ax.set_ylabel("X[n]")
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


def render_comparison(signals):
    """Render two signals side by side for comparison."""
    if len(signals) != 2:
        st.info("Select exactly two signals to compare.")
        return

    fig, axes = plt.subplots(2, 2, figsize=(14, 8))

    for column, signal in enumerate(signals):
        x = np.array(signal.indices)
        y = np.array(signal.values)

        discrete_ax = axes[0, column]
        continuous_ax = axes[1, column]

        discrete_ax.stem(x, y)
        discrete_ax.set_title(f"{signal.name} - Discrete")
        discrete_ax.set_xlabel("X")
        discrete_ax.set_ylabel("X[n]")
        discrete_ax.grid(True)

        continuous_ax.plot(x, y)
        continuous_ax.axhline(0, linewidth=1)
        continuous_ax.set_title(f"{signal.name} - Continuous")
        continuous_ax.set_xlabel("X")
        continuous_ax.set_ylabel("Y")
        continuous_ax.grid(True)

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def render_multi_comparison(signals, representation):
    """Render each signal separately for comparison."""
    if len(signals) < 2:
        st.info("Select at least two signals to compare.")
        return

    show_discrete = representation in ["Both", "Discrete"]
    show_continuous = representation in ["Both", "Continuous"]

    columns = 2 if representation == "Both" else 1

    if columns == 2:
        figsize = (14, 5 * len(signals))
    else:
        figsize = (14, 5 * len(signals))

    fig, axes = plt.subplots(
        len(signals),
        columns,
        figsize=figsize,
        squeeze=False,
    )

    for row, signal in enumerate(signals):
        x = np.array(signal.indices)
        y = np.array(signal.values)

        column = 0

        if show_discrete:
            discrete_ax = axes[row, column]

            discrete_ax.stem(x, y)
            discrete_ax.set_title(f"{signal.name} - Discrete")
            discrete_ax.set_xlabel("X")
            discrete_ax.set_ylabel("X[n]")
            discrete_ax.grid(True)

            column += 1

        if show_continuous:
            continuous_ax = axes[row, column]

            continuous_ax.plot(x, y)
            continuous_ax.axhline(0, linewidth=1)
            continuous_ax.set_title(f"{signal.name} - Continuous")
            continuous_ax.set_xlabel("X")
            continuous_ax.set_ylabel("Y")
            continuous_ax.grid(True)

    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
