import streamlit as st

from core.operations import time_domain as td
from ui.state import commit, get_inputs, safe

OPS = [
    "Smoothing (moving average)",
    "Sharpening (1st and 2nd derivative)",
    "Delay / advance",
    "Fold",
    "Fold, then delay / advance",
    "Remove DC component",
]


def _shift_controls():
    c1, c2 = st.columns(2)
    k = int(c1.number_input("Steps k", min_value=0, value=1, step=1, key="td_k"))
    mode = c2.radio("Direction", ["Delay", "Advance"], horizontal=True, key="td_dir")
    return k, mode == "Advance"


def render():
    op = st.selectbox("Operation", OPS, key="td_op")
    inputs = get_inputs("time", 1, 1)
    e = inputs[0] if inputs else None

    extra = None
    if op == OPS[0]:
        n = len(e.signal) if e else 2
        # points = 1 is excluded: core.smoothing slices indices[:-(points-1)] which is empty for 1
        extra = int(st.number_input("Number of points in the average", min_value=2, max_value=max(2, n),
                                    value=min(3, max(2, n)), step=1, key="td_pts"))
    elif op in (OPS[2], OPS[4]):
        extra = _shift_controls()

    if not st.button("Apply operation", type="primary", disabled=inputs is None, key="td_run"):
        return

    sig, name = e.signal, e.name
    if op == OPS[0]:
        commit([(safe(td.smoothing, sig, extra), f"Smooth({name}, {extra} pts)")])
    elif op == OPS[1]:
        commit([(safe(td.first_derivative, sig), f"D1({name})"),
                (safe(td.second_derivative, sig), f"D2({name})")])
    elif op == OPS[2]:
        k, adv = extra
        commit([(safe(td.shift_signal, sig, k, adv), f"{name} {'advanced' if adv else 'delayed'} {k}")])
    elif op == OPS[3]:
        commit([(safe(td.fold_signal, sig), f"Fold({name})")])
    elif op == OPS[4]:
        k, adv = extra
        folded = safe(td.fold_signal, sig)
        res = folded if isinstance(folded, str) else safe(td.shift_signal, folded, k, adv)
        commit([(res, f"Fold({name}) {'advanced' if adv else 'delayed'} {k}")])
    else:
        commit([(safe(td.remove_dc_component, sig), f"NoDC({name})")])
