import numpy as np


class Signal:
    def __init__(
        self,
        signal_type: bool,
        periodic: bool,
        samples: list[list[int | float | complex]],
    ):
        self.signal_type: bool = signal_type
        self.periodic: bool = periodic
        self.samples: list[list[int | float | complex]] = samples

    @property
    # indices in time domain and frequencies in frequency domain
    def indices(self) -> list[int | float | complex] | str:
        return np.array([sample[0] for sample in self.samples])

    @property
    def amplitudes(self) -> list[int | float | complex]:
        return np.array([sample[1] for sample in self.samples])

    @property
    def phases(self) -> list[int | float | complex] | str:
        if self.signal_type == True:
            return np.array([sample[2] for sample in self.samples])
        else:
            return "Time domain signals do not have a phase. Please use the amplitudes property instead."

    @property
    def dominant_frequency(self) -> int | float:
        if self.signal_type != True:
            raise ValueError("Signal must be in the frequency domain.")
        dominant_idx = np.argmax(self.amplitudes)
        return self.indices[dominant_idx]

    def __repr__(self) -> str:
        return f"Signal(type={self.signal_type}, periodic={self.periodic}, samples={self.samples})"

    def __len__(self):
        return len(self.samples)
