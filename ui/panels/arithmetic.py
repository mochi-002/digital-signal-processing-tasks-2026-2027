import streamlit as st

from core.operations import arithmetic as ar
from ui.state import commit, get_inputs, safe

OPS = ["Addition", "Subtraction", "Multiplication (by constant)", "Squaring", "Normalization", "Accumulation"]


def _same_length(entries):
    if len({len(e.signal) for e in entries}) > 1:
        return "Error: all signals must have the same number of samples."
    return None


def render():
    op = st.selectbox("Operation", OPS, key="ar_op")

    if op == "Addition":
        inputs = get_inputs("time", 2, None)
        run = st.button("Apply operation", type="primary", disabled=inputs is None, key="ar_run")
        if run:
            err = _same_length(inputs)
            if err:
                st.error(err)
            else:
                commit([(safe(ar.add, [e.signal for e in inputs]), "Sum(" + ", ".join(e.name for e in inputs) + ")")])

    elif op == "Subtraction":
        inputs = get_inputs("time", 2, None)
        rev = st.checkbox("Reverse order", key="ar_rev")
        if inputs:
            ordered = inputs[::-1] if rev else inputs
            st.caption("Result = " + " − ".join(e.name for e in ordered) + "  (library order; first signal minus the rest)")
        run = st.button("Apply operation", type="primary", disabled=inputs is None, key="ar_run")
        if run:
            err = _same_length(inputs)
            if err:
                st.error(err)
            else:
                commit([(safe(ar.subtract, [e.signal for e in ordered]), "Diff(" + ", ".join(e.name for e in ordered) + ")")])

    elif op.startswith("Multiplication"):
        inputs = get_inputs("time", 1, 1)
        k = st.number_input("Constant", value=2.0, step=0.5, format="%g", key="ar_k")
        st.caption("Use −1 to invert the signal.")
        if st.button("Apply operation", type="primary", disabled=inputs is None, key="ar_run"):
            e = inputs[0]
            commit([(safe(ar.multiply, e.signal, float(k)), f"{e.name} × {k:g}")])

    elif op == "Normalization":
        inputs = get_inputs("time", 1, 1)
        rng = st.radio("Normalize to", ["0 to 1", "−1 to 1"], horizontal=True, key="ar_rng")
        if st.button("Apply operation", type="primary", disabled=inputs is None, key="ar_run"):
            e = inputs[0]
            amps = e.signal.amplitudes
            if amps.max() == amps.min():
                st.error("Error: the signal is constant, so it cannot be normalized.")
            else:
                commit([(safe(ar.normalize, e.signal, rng == "0 to 1"), f"Norm({e.name}, {rng})")])

    else:  # Squaring / Accumulation
        inputs = get_inputs("time", 1, 1)
        if st.button("Apply operation", type="primary", disabled=inputs is None, key="ar_run"):
            e = inputs[0]
            if op == "Squaring":
                commit([(safe(ar.square, e.signal), f"Square({e.name})")])
            else:
                commit([(safe(ar.accumulate, e.signal), f"Accum({e.name})")])
