import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from ui.plots import plot_time, plot_spectrum


def samples_df(entry) -> pd.DataFrame:
    sig = entry.signal
    cols = ["k", "amplitude", "phase"] if entry.is_freq else ["n", "amplitude"]
    df = pd.DataFrame(sig.samples, columns=cols)
    if df["amplitude"].dtype.kind == "c":  # complex output of IDFT
        df["amplitude"] = df["amplitude"].astype(str)
    return df


def _show(fig):
    st.pyplot(fig)
    plt.close(fig)


def render_viewer():
    ss = st.session_state
    st.subheader("Signal viewer")
    entries = [ss.signals[i] for i in ss.shown_ids if i in ss.signals]
    if not entries:
        st.info("Nothing to show yet. Load a file, select signals in the sidebar and press **Show selected**.")
        return

    c1, c2 = st.columns(2)
    rep = c1.radio("Representation", ["Continuous", "Discrete", "Both"], horizontal=True, key="rep")
    layout = c2.radio("Layout (several signals)", ["Overlay", "Side by side"], horizontal=True, key="layout")

    time_entries = [e for e in entries if not e.is_freq]
    freq_entries = [e for e in entries if e.is_freq]

    if time_entries:
        if layout == "Overlay" or len(time_entries) == 1:
            _show(plot_time([(e.name, e.signal) for e in time_entries], rep))
        else:
            per_row = 1 if rep == "Both" else 2
            for start in range(0, len(time_entries), per_row):
                cols = st.columns(per_row)
                for col, e in zip(cols, time_entries[start:start + per_row]):
                    with col:
                        st.caption(e.name)
                        _show(plot_time([(e.name, e.signal)], rep))

    for e in freq_entries:
        _show(plot_spectrum(e.signal, e.fs, e.name))
        if e.fs is None:
            st.caption(f"“{e.name}”: sampling frequency unknown, x axis shows the index k. "
                       "Set it under Frequency Domain → Frequency vs. amplitude / phase.")

    with st.expander("Sample values"):
        for e in entries:
            st.caption(f"{e.name}  (N = {len(e.signal)}, {'periodic' if e.signal.periodic else 'non-periodic'})")
            st.dataframe(samples_df(e), height=200)
