"""Session-state helpers: signal library, selection, flash messages."""

from __future__ import annotations

from dataclasses import dataclass

import streamlit as st

from core.signal import Signal


@dataclass
class Entry:
    id: int
    name: str
    signal: Signal
    fs: float | None = None  # sampling frequency (set for spectra made by the DFT)

    @property
    def is_freq(self) -> bool:
        return bool(self.signal.signal_type)


def init_state():
    ss = st.session_state
    ss.setdefault("signals", {})  # id -> Entry (insertion order = library order)
    ss.setdefault("next_id", 1)
    ss.setdefault("shown_ids", [])  # ids displayed in the viewer
    ss.setdefault("pending_select", None)  # ids to select on next run
    ss.setdefault("flash", None)
    ss.setdefault("quant_result", None)
    ss.setdefault("uploader_key", 0)


# ---------- library ----------
def unique_name(base: str) -> str:
    names = {e.name for e in st.session_state.signals.values()}
    if base not in names:
        return base
    i = 2
    while f"{base} ({i})" in names:
        i += 1
    return f"{base} ({i})"


def add_signal(signal: Signal, name: str, fs: float | None = None) -> Entry:
    ss = st.session_state
    entry = Entry(ss.next_id, unique_name(name), signal, fs)
    ss.signals[entry.id] = entry
    ss.next_id += 1
    return entry


def selected_entries() -> list[Entry]:
    ss = st.session_state
    return [e for sid, e in ss.signals.items() if ss.get(f"sel_{sid}")]


def apply_pending_selection():
    """Widget keys can only be assigned before the widget exists in a run."""
    ss = st.session_state
    if ss.pending_select is None:
        return
    for sid in ss.signals:
        ss[f"sel_{sid}"] = sid in ss.pending_select
    ss.pending_select = None


# ---------- button callbacks (run before the script reruns) ----------
def select_all():
    for sid in st.session_state.signals:
        st.session_state[f"sel_{sid}"] = True


def clear_selection():
    for sid in st.session_state.signals:
        st.session_state[f"sel_{sid}"] = False


def delete_ids(ids: list[int]):
    ss = st.session_state
    for sid in ids:
        ss.signals.pop(sid, None)
        ss.pop(f"sel_{sid}", None)
    ss.shown_ids = [i for i in ss.shown_ids if i in ss.signals]


def delete_selected():
    delete_ids([e.id for e in selected_entries()])


def delete_all():
    delete_ids(list(st.session_state.signals))


def show_selected():
    st.session_state.shown_ids = [e.id for e in selected_entries()]


def clear_view():
    st.session_state.shown_ids = []


# ---------- feedback ----------
def flash(kind: str, msg: str):
    st.session_state.flash = (kind, msg)


def show_flash():
    f = st.session_state.flash
    if f:
        getattr(st, f[0])(f[1])
        st.session_state.flash = None


def safe(fn, *args, **kwargs):
    """Call a core function; turn exceptions into an error string."""
    try:
        return fn(*args, **kwargs)
    except Exception as exc:  # noqa: BLE001
        return f"Error: {exc}"


def commit(
    items: list[tuple], fs: float | None = None, show_count: int | None = None
) -> bool:
    """
    Store results of an operation in the library.
    items: [(Signal | error-str | None, name), ...]
    The new signals become the only selected + displayed ones, so operations chain naturally.
    show_count: if given, only the first show_count results are selected/displayed (the rest are just stored).
    """
    for result, _ in items:
        if isinstance(result, str):
            st.error(result)
            return False
        if result is None:
            st.error("Operation failed: the requested component was not found.")
            return False
    entries = [add_signal(sig, name, fs) for sig, name in items]
    ids = [e.id for e in entries]
    keep = ids if show_count is None else ids[:show_count]
    st.session_state.pending_select = keep
    st.session_state.shown_ids = keep
    flash("success", "Added to library: " + ", ".join(e.name for e in entries))
    st.rerun()
    return True


def get_inputs(
    domain: str, min_n: int = 1, max_n: int | None = 1
) -> list[Entry] | None:
    """Selected signals if they satisfy domain/count; otherwise show a hint and return None."""
    want_freq = domain == "freq"
    label = "frequency-domain" if want_freq else "time-domain"
    sel = selected_entries()
    bad = [e.name for e in sel if e.is_freq != want_freq]
    if bad:
        st.warning(
            f"This operation needs {label} signals. Not {label}: {', '.join(bad)}."
        )
        return None
    if len(sel) < min_n or (max_n is not None and len(sel) > max_n):
        if max_n == min_n:
            need = f"exactly {min_n}"
        elif max_n is None:
            need = f"at least {min_n}"
        else:
            need = f"{min_n} to {max_n}"
        st.info(
            f"Select {need} {label} signal(s) in the sidebar ({len(sel)} selected)."
        )
        return None
    return sel
