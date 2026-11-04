import matplotlib.pyplot as plt
import numpy as np

COLORS = plt.rcParams["axes.prop_cycle"].by_key()["color"]


def _real(a):
    return np.real(np.asarray(a))


def _draw(ax, x, y, mode, label, color):
    if mode == "Continuous":
        ax.plot(x, y, color=color, label=label, linewidth=1.8)
    else:
        c = ax.stem(x, y, basefmt=" ")
        c.markerline.set_color(color)
        c.stemlines.set_color(color)
        c.markerline.set_label(label)


def plot_time(items, representation):
    """items: [(name, Signal)]; representation: Continuous | Discrete | Both."""
    modes = ["Continuous", "Discrete"] if representation == "Both" else [representation]
    fig, axes = plt.subplots(1, len(modes), figsize=(6.2 * len(modes), 3.6), squeeze=False)
    for ax, mode in zip(axes[0], modes):
        for i, (name, sig) in enumerate(items):
            _draw(ax, _real(sig.indices), _real(sig.amplitudes), mode, name, COLORS[i % len(COLORS)])
        ax.axhline(0, color="gray", linewidth=0.6)
        ax.set_title(mode)
        ax.set_xlabel("n")
        ax.set_ylabel("x[n]")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
    fig.tight_layout()
    return fig


def plot_spectrum(spec, fs, name=""):
    n = len(spec)
    idx = _real(spec.indices)
    x = idx * fs / n if fs else idx
    xlabel = "Frequency (Hz)" if fs else "Frequency index k"
    amps = np.abs(spec.amplitudes)
    peak = amps.max() if len(amps) else 0
    norm = amps / peak if peak else np.zeros_like(amps, dtype=float)

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.6))
    a1.stem(x, norm, basefmt=" ")
    a1.set_title(f"{name}: frequency vs. normalized amplitude")
    a1.set_ylabel("Normalized amplitude")
    a2.stem(x, _real(spec.phases).astype(float), basefmt=" ")
    a2.set_title(f"{name}: frequency vs. phase")
    a2.set_ylabel("Phase (rad)")
    for ax in (a1, a2):
        ax.set_xlabel(xlabel)
        ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_quantization(idx, original, quantized, errors):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.6))
    a1.plot(idx, original, label="Original", linewidth=1.8)
    a1.step(idx, quantized, where="mid", label="Quantized", color=COLORS[1])
    a1.plot(idx, quantized, "o", color=COLORS[1], markersize=3)
    a1.set_title("Original vs. quantized")
    a1.legend(fontsize=8)
    c = a2.stem(idx, errors, basefmt=" ")
    c.markerline.set_color(COLORS[3])
    c.stemlines.set_color(COLORS[3])
    a2.set_title("Quantization error (quantized − original)")
    for ax in (a1, a2):
        ax.set_xlabel("n")
        ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig
