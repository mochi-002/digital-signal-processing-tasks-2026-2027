"""Reading / writing signal .txt files.

Format (lab standard):
    line 1: SignalType   0 = time domain, 1 = frequency domain
    line 2: IsPeriodic   0 / 1
    line 3: N            number of samples
    next N lines: "index amplitude"  or  "frequency amplitude phase"
Header-less files with two columns are read as non-periodic time-domain signals.
A trailing 'f' on numbers (e.g. 1.57f) is accepted.
"""
import numpy as np

from core.signal import Signal


def _num(tok: str) -> float:
    return float(tok.strip().rstrip("fF"))


def _index(tok: str):
    v = _num(tok)
    return int(v) if v.is_integer() else v


def parse_signal(text: str) -> Signal:
    rows = [ln.replace(",", " ").split() for ln in text.splitlines() if ln.strip()]
    if not rows:
        raise ValueError("The file is empty.")

    has_header = len(rows) >= 3 and all(len(r) == 1 for r in rows[:3])
    if has_header:
        sig_type = bool(int(_num(rows[0][0])))
        periodic = bool(int(_num(rows[1][0])))
        n = int(_num(rows[2][0]))
        body = rows[3:3 + n]
        if len(body) < n:
            raise ValueError(f"Header says {n} samples but only {len(body)} lines were found.")
    else:
        body = rows
        sig_type = len(rows[0]) >= 3
        periodic = False

    ncols = 3 if sig_type else 2
    samples = []
    for r in body:
        if len(r) < ncols:
            raise ValueError(f"Expected {ncols} values per line, got: {' '.join(r)}")
        samples.append([_index(r[0]), *[_num(t) for t in r[1:ncols]]])
    return Signal(signal_type=sig_type, periodic=periodic, samples=samples)


def _fmt(v) -> str:
    v = float(np.real(v))
    return str(int(v)) if v.is_integer() else format(v, ".10g")


def to_txt(sig: Signal) -> str:
    lines = [str(int(bool(sig.signal_type))), str(int(bool(sig.periodic))), str(len(sig))]
    lines += [" ".join(_fmt(v) for v in s) for s in sig.samples]
    return "\n".join(lines) + "\n"
