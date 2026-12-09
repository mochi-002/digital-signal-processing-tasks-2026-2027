import streamlit as st

from core.operations import time_domain as td
from ui.panels import fir_filter
from ui.state import commit, get_inputs, safe

OPS = [
    "Smoothing (moving average)",
    "Sharpening (1st and 2nd derivative)",
    "Delay / advance",
    "Fold",
    "Fold, then delay / advance",
    "Remove DC component",
    "Convolution (two signals)",
    "Filtering (FIR window method)",
]


def _load_convolve():
    """
    Expected core API:  convolve(x: Signal, h: Signal) -> Signal | str
    Looked up in core/operations/convolution.py first, then core/operations/time_domain.py.
    Adjust this one function if you name/place it differently.
    """
    try:
        from core.operations.convolution import convolve

        return convolve
    except ImportError:
        pass
    try:
        from core.operations.time_domain import convolve

        return convolve
    except ImportError:
        return None


def _shift_controls():
    c1, c2 = st.columns(2)
    k = int(c1.number_input("Steps k", min_value=0, value=1, step=1, key="td_k"))
    mode = c2.radio("Direction", ["Delay", "Advance"], horizontal=True, key="td_dir")
    return k, mode == "Advance"


def render():
    op = st.selectbox("Operation", OPS, key="td_op")
    is_conv = op == OPS[6]
    is_fir = op == OPS[7]
    if is_fir:
        inputs = (
            []
        )  # specs only; the signal to filter (optional) is chosen inside the filter panel
    else:
        n_in = 2 if is_conv else 1
        inputs = get_inputs("time", n_in, n_in)
    e = inputs[0] if inputs else None

    if is_conv and inputs:
        a, b = inputs
        st.caption(
            f"y = {a.name} ∗ {b.name}  →  {len(a.signal) + len(b.signal) - 1} samples "
            f"(N₁ + N₂ − 1). Signals are taken in library order."
        )

    extra = None
    if op == OPS[0]:
        n = len(e.signal) if e else 2
        # points = 1 is excluded: core.smoothing slices indices[:-(points-1)] which is empty for 1
        extra = int(
            st.number_input(
                "Number of points in the average",
                min_value=2,
                max_value=max(2, n),
                value=min(3, max(2, n)),
                step=1,
                key="td_pts",
            )
        )
    elif op in (OPS[2], OPS[4]):
        extra = _shift_controls()
    elif op == OPS[7]:
        extra = fir_filter.controls()
        fir_filter.show_download()

    if not st.button(
        "Apply operation", type="primary", disabled=inputs is None, key="td_run"
    ):
        return

    if is_fir:
        fir_filter.apply(extra, _load_convolve())
        return

    sig, name = e.signal, e.name
    if is_conv:
        convolve = _load_convolve()
        if convolve is None:
            st.error(
                "`convolve` was not found in core/operations/convolution.py or core/operations/time_domain.py."
            )
            return
        b = inputs[1]
        commit([(safe(convolve, sig, b.signal), f"Conv({name}, {b.name})")])
    elif op == OPS[0]:
        commit([(safe(td.smoothing, sig, extra), f"Smooth({name}, {extra} pts)")])
    elif op == OPS[1]:
        commit(
            [
                (safe(td.first_derivative, sig), f"D1({name})"),
                (safe(td.second_derivative, sig), f"D2({name})"),
            ]
        )
    elif op == OPS[2]:
        k, adv = extra
        commit(
            [
                (
                    safe(td.shift_signal, sig, k, adv),
                    f"{name} {'advanced' if adv else 'delayed'} {k}",
                )
            ]
        )
    elif op == OPS[3]:
        commit([(safe(td.fold_signal, sig), f"Fold({name})")])
    elif op == OPS[4]:
        k, adv = extra
        folded = safe(td.fold_signal, sig)
        res = (
            folded if isinstance(folded, str) else safe(td.shift_signal, folded, k, adv)
        )
        commit([(res, f"Fold({name}) {'advanced' if adv else 'delayed'} {k}")])
    else:
        commit([(safe(td.remove_dc_component, sig), f"NoDC({name})")])
