"""FIR filtering (window method) UI. Core API used (core/operations/fir.py):

FIR_filter(filter_type: FilterType, fc: list[float], fs, transition_band, stopband_attenuation) -> coefficients
FilterType, kind_of_window
"""

import re

import numpy as np
import streamlit as st

from core.signal import Signal
from ui.io_utils import to_txt
from ui.state import commit, flash, safe

TYPES = {
    "Low pass": "LOW",
    "High pass": "HIGH",
    "Band pass": "BAND_PASS",
    "Band stop": "BAND_STOP",
}


def _adjusted(ftype: str, f: list[float], tb: float) -> list[float]:
    """Cut-offs shifted by half the transition band (the core does the same internally)."""
    h = tb / 2
    if ftype == "Low pass":
        return [f[0] + h]
    if ftype == "High pass":
        return [f[0] - h]
    if ftype == "Band pass":
        return [f[0] - h, f[1] + h]
    return [f[0] + h, f[1] - h]  # Band stop


_TYPE_ALIASES = {
    "lowpass": "Low pass",
    "low": "Low pass",
    "highpass": "High pass",
    "high": "High pass",
    "bandpass": "Band pass",
    "bandstop": "Band stop",
}
_KEY_ALIASES = {
    "filtertype": "ftype",
    "type": "ftype",
    "fs": "fs",
    "samplingfrequency": "fs",
    "stopbandattenuation": "atten",
    "attenuation": "atten",
    "fc": "fc",
    "cutofffrequency": "fc",
    "f1": "f1",
    "f2": "f2",
    "transitionband": "tb",
}


def _squash(text: str) -> str:
    return re.sub(r"[\s_\-]", "", text).lower()


def parse_specs(text: str) -> dict:
    """
    Read a specs file made of `Key = value` lines, e.g.
        FilterType = Low pass / FS = 8000 / StopBandAttenuation = 50 / FC = 1500 / TransitionBand = 500
    Keys are case-insensitive; blank lines and lines starting with # are ignored.
    """
    raw = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.split(r"[=:]", line, maxsplit=1)
        if len(m) != 2:
            raise ValueError(f"Cannot read line: {line!r} (expected Key = value)")
        key = _KEY_ALIASES.get(_squash(m[0]))
        if key is None:
            raise ValueError(f"Unknown key: {m[0].strip()!r}")
        raw[key] = m[1].strip()

    for req in ("ftype", "fs", "atten", "tb"):
        if req not in raw:
            raise ValueError(f"Missing value for {req!r}.")
    ftype = _TYPE_ALIASES.get(_squash(raw["ftype"]))
    if ftype is None:
        raise ValueError(
            f"Unknown FilterType: {raw['ftype']!r} (use Low pass, High pass, Band pass or Band stop)."
        )

    def num(key):
        if key not in raw:
            raise ValueError(f"Missing value for {key.upper()}.")
        return float(
            re.sub(r"[A-Za-z]+$", "", raw[key]).strip()
        )  # allows units like 8000 Hz / 50 dB

    spec = {"ftype": ftype, "fs": num("fs"), "atten": num("atten"), "tb": num("tb")}
    if ftype in ("Low pass", "High pass"):
        spec["fc"] = num("fc")
    else:
        spec["f1"], spec["f2"] = num("f1"), num("f2")

    if not 1 <= spec["atten"] <= 74:
        raise ValueError("StopBandAttenuation must be between 1 and 74 dB.")
    if (
        spec["fs"] < 1
        or spec["tb"] < 0.001
        or any(spec.get(k, 1) < 0.001 for k in ("fc", "f1", "f2"))
    ):
        raise ValueError("FS, TransitionBand and cut-off frequencies must be positive.")
    return spec


_DEFAULTS = {
    "fir_type": "Low pass",
    "fir_fs": 1000.0,
    "fir_tb": 50.0,
    "fir_att": 50.0,
    "fir_fc": 100.0,
    "fir_f1": 100.0,
    "fir_f2": 200.0,
}


def _load_specs_file():
    ss = st.session_state
    ss.setdefault("fir_up_key", 0)
    up = st.file_uploader(
        "Load specifications from .txt (optional)",
        type=["txt"],
        key=f"fir_up_{ss.fir_up_key}",
    )
    if up is None:
        return
    try:
        spec = parse_specs(up.getvalue().decode("utf-8-sig"))
        ss.fir_type, ss.fir_fs, ss.fir_tb, ss.fir_att = (
            spec["ftype"],
            spec["fs"],
            spec["tb"],
            spec["atten"],
        )
        if "fc" in spec:
            ss.fir_fc = spec["fc"]
        else:
            ss.fir_f1, ss.fir_f2 = spec["f1"], spec["f2"]
        flash("success", f"Loaded filter specifications from {up.name}.")
    except Exception as exc:  # noqa: BLE001
        flash("error", f"Could not read {up.name}: {exc}")
    ss.fir_up_key += 1  # reset the uploader so the same file can be loaded again
    st.rerun()


def controls() -> dict:
    for k, v in _DEFAULTS.items():
        st.session_state.setdefault(k, v)
    _load_specs_file()

    ftype = st.selectbox("Filter type", list(TYPES), key="fir_type")
    c1, c2 = st.columns(2)
    fs = float(
        c1.number_input(
            "Sampling frequency fs (Hz)", min_value=1.0, format="%g", key="fir_fs"
        )
    )
    tb = float(
        c2.number_input(
            "Transition band (Hz)", min_value=0.001, format="%g", key="fir_tb"
        )
    )
    atten = float(
        st.number_input(
            "Stop-band attenuation δs (dB)",
            min_value=1.0,
            max_value=74.0,
            step=1.0,
            format="%g",
            key="fir_att",
        )
    )
    if ftype in ("Low pass", "High pass"):
        f = [
            float(
                st.number_input(
                    "Cut-off frequency fc (Hz)",
                    min_value=0.001,
                    format="%g",
                    key="fir_fc",
                )
            )
        ]
    else:
        c3, c4 = st.columns(2)
        f = [
            float(
                c3.number_input("f1 (Hz)", min_value=0.001, format="%g", key="fir_f1")
            ),
            float(
                c4.number_input("f2 (Hz)", min_value=0.001, format="%g", key="fir_f2")
            ),
        ]

    # optional: filter any time-domain signal from the library with the designed coefficients
    ss = st.session_state
    time_entries = {i: e for i, e in ss.signals.items() if not e.is_freq}
    options = [None, *time_entries]
    if ss.get("fir_target") not in options:  # the chosen signal may have been deleted
        ss.fir_target = None
    target = st.selectbox(
        "Signal to filter (optional)",
        options,
        key="fir_target",
        format_func=lambda i: (
            "None: design the filter only" if i is None else time_entries[i].name
        ),
    )

    p = {"ftype": ftype, "fs": fs, "tb": tb, "atten": atten, "f": f, "target": target}
    err = _validate(p)
    if err:
        st.warning(err)
    else:
        adj = _adjusted(ftype, f, tb)
        info = "Adjusted cut-off(s): " + ", ".join(f"{a:g} Hz" for a in adj)
        info += " → normalized: " + ", ".join(f"{a / fs:.5g}" for a in adj)
        try:
            from core.operations.fir import kind_of_window

            info += f"  |  Window: {kind_of_window(atten).value}"
        except Exception:  # noqa: BLE001
            pass
        st.caption(info)
    return p


def _validate(p: dict) -> str | None:
    ftype, fs, tb, f = p["ftype"], p["fs"], p["tb"], p["f"]
    nyq = fs / 2
    if any(v >= nyq for v in f):
        return f"Cut-off frequencies must be below fs/2 = {nyq:g} Hz."
    if len(f) == 2 and f[0] >= f[1]:
        return "f1 must be smaller than f2."
    adj = _adjusted(ftype, f, tb)
    if any(a <= 0 or a >= nyq for a in adj):
        return "The cut-off, shifted by half the transition band, falls outside (0, fs/2). Reduce the transition band."
    if ftype == "Band stop" and adj[0] >= adj[1]:
        return "Transition band is too wide for this band-stop range."
    return None


def show_download():
    d = st.session_state.get("fir_download")
    if d:
        st.download_button(
            f"Download coefficients (N = {d['N']}) as .txt",
            d["text"],
            file_name=d["name"],
            key="fir_dl",
        )


def apply(p: dict, convolve=None):
    """
    Design the filter from the specs. If a target signal was chosen, convolve it with the
    coefficients too. `convolve(x, h)` is the core convolution (a NumPy fallback is used if None).
    """
    err = _validate(p)
    if err:
        st.error(err)
        return
    from core.operations.fir import FIR_filter, FilterType

    h = safe(
        FIR_filter, FilterType[TYPES[p["ftype"]]], p["f"], p["fs"], p["tb"], p["atten"]
    )
    if isinstance(h, str):
        st.error(h)
        return
    h = np.asarray(h, dtype=float)
    N = len(h)
    n = np.arange(-(N // 2), N // 2 + 1)
    coef = Signal(
        signal_type=False,
        periodic=False,
        samples=[[int(i), float(v)] for i, v in zip(n, h)],
    )

    tag = p["ftype"].lower().replace(" ", "")
    st.session_state.fir_download = {
        "name": f"fir_{tag}_coefficients.txt",
        "text": to_txt(coef),
        "N": N,
    }
    coef_item = (coef, f"FIR {p['ftype']} (N={N})")

    entry = st.session_state.signals.get(p.get("target"))
    if entry is None:
        commit([coef_item])
        return

    if convolve is not None:
        y = safe(convolve, entry.signal, coef)
    else:  # fallback if core convolve isn't available
        vals = np.convolve(np.real(entry.signal.amplitudes), h)
        start = entry.signal.indices[0] + n[0]
        y = Signal(
            signal_type=False,
            periodic=False,
            samples=[[start + i, float(v)] for i, v in enumerate(vals)],
        )
    # the filtered signal is shown; the coefficients are only stored in the library
    commit([(y, f"Filtered({entry.name}, {p['ftype']})"), coef_item], show_count=1)
