"""Correlation menu. Everything is built on one core function:

    from core.operations.correlation import norm_cross_corr
    norm_cross_corr(x1, x2=None) -> Signal     (x2=None means auto-correlation)

Time delay analysis is computed here from the correlation peak (no extra core function needed).
"""

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from core.operations.correlation import norm_cross_corr
from core.signal import Signal
from ui.plots import plot_time
from ui.state import commit, get_inputs, safe

OPS = [
    "Normalized cross-correlation",
    "Normalized auto-correlation",
    "Cross-correlation of periodic signals",
    "Time delay analysis",
]


def render():
    op = st.selectbox("Operation", OPS, key="co_op")
    n_in = 1 if op == OPS[1] else 2
    inputs = get_inputs("time", n_in, n_in)

    pair = None
    if n_in == 2 and inputs:
        swap = st.checkbox("Swap order (use second signal as x)", key="co_swap")
        pair = inputs[::-1] if swap else inputs
        st.caption(f"x = {pair[0].name},  y = {pair[1].name}")
        if op in (OPS[2], OPS[3]):
            not_periodic = [e.name for e in inputs if not e.signal.periodic]
            if not_periodic:
                st.warning(
                    "Not marked periodic in the file: "
                    + ", ".join(not_periodic)
                    + ". Continuing anyway."
                )
        if len(pair[0].signal) != len(pair[1].signal):
            st.caption(
                f"Different lengths: both are zero-padded to N₁ + N₂ − 1 = "
                f"{len(pair[0].signal) + len(pair[1].signal) - 1} samples."
            )

    Ts = None
    if op == OPS[3]:
        unit = st.radio(
            "Sampling given as",
            ["Sampling period Ts (s)", "Sampling frequency fs (Hz)"],
            horizontal=True,
            key="co_unit",
        )
        by_period = unit.startswith("Sampling period")
        val = st.number_input(
            "Value",
            min_value=1e-9,
            value=0.001 if by_period else 1000.0,
            format="%g",
            key=f"co_ts_{'T' if by_period else 'F'}",
        )
        Ts = float(val) if by_period else 1.0 / float(val)
        st.caption(f"Ts = {Ts:.6g} s")

    if not st.button(
        "Apply operation", type="primary", disabled=inputs is None, key="co_run"
    ):
        return

    if op == OPS[1]:
        e = inputs[0]
        commit([(safe(norm_cross_corr, e.signal), f"AutoCorr({e.name})")])
    elif op == OPS[0]:
        x, y = pair
        commit(
            [
                (
                    safe(norm_cross_corr, x.signal, y.signal),
                    f"CrossCorr({x.name}, {y.name})",
                )
            ]
        )
    elif op == OPS[2]:
        x, y = pair
        commit(
            [
                (
                    safe(norm_cross_corr, x.signal, y.signal),
                    f"PeriodicCorr({x.name}, {y.name})",
                )
            ]
        )
    else:
        _time_delay(pair[0], pair[1], Ts)


def _time_delay(x, y, Ts):
    corr = safe(norm_cross_corr, x.signal, y.signal)
    if not isinstance(corr, Signal):
        st.error(corr)
        return

    idx, amp = np.real(corr.indices), np.real(corr.amplitudes)
    peak = int(np.argmax(amp))
    lag = int(idx[peak])
    n = len(corr)

    st.markdown(f"**Time delay between “{x.name}” and “{y.name}”**")
    c1, c2, c3 = st.columns(3)
    c1.metric("Peak lag (samples)", lag)
    c2.metric("Estimated delay", f"{lag * Ts:.6g} s")
    c3.metric("Peak value", f"{amp[peak]:.4g}")
    st.caption(
        "Positive delay: y is x delayed by that amount. The correlation is circular, so a lag of "
        f"{lag} is the same as {lag - n} (= {(lag - n) * Ts:.6g} s) if you read it as y leading x."
    )
    fig = plot_time([("Normalized correlation", corr)], "Discrete")
    st.pyplot(fig)
    plt.close(fig)
