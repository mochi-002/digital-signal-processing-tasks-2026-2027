import math

import pandas as pd
import streamlit as st

from core.operations.quantize import quantize
from core.signal import Signal
from ui.plots import plot_quantization
from ui.state import commit, get_inputs, safe
import matplotlib.pyplot as plt


def render():
    inputs = get_inputs("time", 1, 1)
    mode = st.radio("Specify by", ["Number of bits", "Number of levels"], horizontal=True, key="q_mode")
    if mode == "Number of bits":
        bits = int(st.number_input("Number of bits", 1, 16, 3, step=1, key="q_bits"))
        levels = 2 ** bits
        st.caption(f"{bits} bit(s) → {levels} levels")
    else:
        levels = int(st.number_input("Number of levels", 2, 65536, 8, step=1, key="q_levels"))
        bits = math.ceil(math.log2(levels))
        st.caption(f"{levels} levels → {bits} bit(s) per code")

    if st.button("Apply quantization", type="primary", disabled=inputs is None, key="q_run"):
        e = inputs[0]
        res = safe(quantize, e.signal, num_bits=bits) if mode == "Number of bits" else safe(quantize, e.signal, q_levels=levels)
        if isinstance(res, str):
            st.error(res)
        else:
            st.session_state.quant_result = {
                "entry_id": e.id, "name": e.name, "periodic": e.signal.periodic,
                "idx": e.signal.indices.tolist(), "orig": e.signal.amplitudes.tolist(),
                "res": res, "levels": levels, "bits": bits,
            }

    r = st.session_state.quant_result
    if not r or r["entry_id"] not in st.session_state.signals:
        return

    res = r["res"]
    st.markdown(f"**Result for “{r['name']}”**: {r['levels']} levels, {r['bits']} bits")
    st.metric("Average error power", f"{res['Average error power']:.6g}")

    fig = plot_quantization(r["idx"], r["orig"], res["Quantized values"], res["Quantization error"])
    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(pd.DataFrame({
        "n": r["idx"],
        "Original": r["orig"],
        "Interval index": res["Interval Indices"],
        "Encoded": res["Encoded values"],
        "Quantized": res["Quantized values"],
        "Error": res["Quantization error"],
    }), height=260)

    if st.button("Save quantized signal to library", key="q_save"):
        sig = Signal(signal_type=False, periodic=r["periodic"],
                     samples=[[i, v] for i, v in zip(r["idx"], res["Quantized values"])])
        commit([(sig, f"Quantized({r['name']}, {r['levels']} lvl)")])
