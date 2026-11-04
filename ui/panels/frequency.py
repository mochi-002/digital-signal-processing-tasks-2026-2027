import copy

import pandas as pd
import streamlit as st

from core.operations import arithmetic as ar
from core.operations import frequency_domain as fd
from ui.state import commit, get_inputs, safe

OPS = [
    "Fourier transform (DFT)",
    "Frequency vs. amplitude / phase",
    "Dominant frequencies",
    "Modify a component",
    "Remove DC component F(0)",
    "Reconstruct (IDFT)",
]


def render():
    op = st.selectbox("Operation", OPS, key="fd_op")
    {OPS[0]: _dft, OPS[1]: _view, OPS[2]: _dominant, OPS[3]: _modify, OPS[4]: _remove_dc, OPS[5]: _idft}[op]()


def _dft():
    inputs = get_inputs("time", 1, 1)
    fs = st.number_input("Sampling frequency (Hz)", min_value=0.001, value=100.0, format="%g", key="fd_fs")
    if inputs and len(inputs[0].signal) > 2000:
        st.warning("The DFT in core is O(N²) in pure Python; this signal may take a while.")
    if st.button("Apply Fourier transform", type="primary", disabled=inputs is None, key="fd_run"):
        e = inputs[0]
        commit([(safe(fd.dft, e.signal), f"DFT({e.name})")], fs=float(fs))


def _view():
    inputs = get_inputs("freq", 1, 1)
    default = float(inputs[0].fs) if inputs and inputs[0].fs else 100.0
    fs = st.number_input("Sampling frequency (Hz)", min_value=0.001, value=default, format="%g", key="fd_fs_view")
    if st.button("Show spectrum", type="primary", disabled=inputs is None, key="fd_run"):
        inputs[0].fs = float(fs)
        st.session_state.shown_ids = [inputs[0].id]


def _dominant():
    inputs = get_inputs("freq", 1, 1)
    default = float(inputs[0].fs) if inputs and inputs[0].fs else 100.0
    fs = st.number_input("Sampling frequency (Hz)", min_value=0.001, value=default, format="%g", key="fd_fs_dom")
    if st.button("Find dominant frequencies", type="primary", disabled=inputs is None, key="fd_run"):
        e = inputs[0]
        dom = safe(fd.get_dominant_frequencies, e.signal)
        if isinstance(dom, str):
            st.error(dom)
            return
        n = len(e.signal)
        norm = ar.normalize(e.signal, True)
        norm_map = dict(zip(norm.indices.tolist(), norm.amplitudes.tolist()))
        raw_map = dict(zip(e.signal.indices.tolist(), e.signal.amplitudes.tolist()))
        rows = [{"k": int(k), "Frequency (Hz)": float(k) * fs / n,
                 "Amplitude": raw_map[k], "Normalized amplitude": norm_map[k]} for k in dom.tolist()]
        if rows:
            st.success(f"{len(rows)} dominant frequenc{'y' if len(rows) == 1 else 'ies'} (normalized amplitude > 0.5)")
            st.dataframe(pd.DataFrame(rows))
        else:
            st.info("No component has a normalized amplitude above 0.5.")


def _modify():
    inputs = get_inputs("freq", 1, 1)
    if not inputs:
        return
    e = inputs[0]
    n = len(e.signal)

    def label(k):
        return f"k = {k}" + (f"  ({k * e.fs / n:.4g} Hz)" if e.fs else "")

    k = st.selectbox("Component", e.signal.indices.tolist(), format_func=label, key=f"fd_k_{e.id}")
    row = next(s for s in e.signal.samples if s[0] == k)
    amp = st.number_input("Amplitude", value=float(row[1]), format="%g", key=f"fd_amp_{e.id}_{k}")
    ph = st.number_input("Phase (rad)", value=float(row[2]), format="%.6g", key=f"fd_ph_{e.id}_{k}")
    if st.button("Apply modification", type="primary", key="fd_run"):
        # deepcopy: core's modify_signal_component only shallow-copies the sample lists
        res = safe(fd.modify_signal_component, copy.deepcopy(e.signal), k, float(amp), float(ph))
        commit([(res, f"{e.name} [k={k} modified]")], fs=e.fs)


def _remove_dc():
    inputs = get_inputs("freq", 1, 1)
    st.caption("Sets amplitude and phase of F(0) to zero, so the spectrum keeps N bins and the IDFT stays valid.")
    if st.button("Remove DC component", type="primary", disabled=inputs is None, key="fd_run"):
        e = inputs[0]
        res = safe(fd.modify_signal_component, copy.deepcopy(e.signal), 0, 0.0, 0.0)
        commit([(res, f"{e.name} [no DC]")], fs=e.fs)


def _idft():
    inputs = get_inputs("freq", 1, 1)
    if inputs and len(inputs[0].signal) > 2000:
        st.warning("The IDFT in core is O(N²) in pure Python; this signal may take a while.")
    if st.button("Reconstruct signal (IDFT)", type="primary", disabled=inputs is None, key="fd_run"):
        e = inputs[0]
        commit([(safe(fd.idft, e.signal), f"IDFT({e.name})")])
