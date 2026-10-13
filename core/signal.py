class Signal:
    """
    Represents a signal and its samples.

    A signal can be either analog or digital, and can be
    either periodic or non-periodic.

    Attributes:
        name: The name of the signal.
        signal_type: The type of signal ("analog" or "digital").
        is_periodic: True if periodic, False if non-periodic, or None if unknown.
        samples: A list of [index, value] pairs representing the signal.
    """

    def __init__(
        self,
        samples: list,
        name: str | None = None,
        signal_type: str | None = None,
        is_periodic: bool | None = None,
    ) -> None:
        if signal_type not in (None, "analog", "digital"):
            raise ValueError("signal_type must be 'analog', 'digital', or None.")

        if is_periodic not in (True, False, None):
            raise ValueError("is_periodic must be True, False, or None.")
        self.name = name
        self.signal_type = signal_type
        self.is_periodic = is_periodic
        self.samples = self._validate_samples(samples)

    @staticmethod
    def _validate_samples(samples: list):
        """Validate and copy the sample pairs."""
        validated_samples = []

        for sample in samples:
            if not isinstance(sample, (list, tuple)) or len(sample) != 2:
                raise ValueError("Each sample must contain exactly [index, value].")

            index, value = sample

            if isinstance(index, bool) or not isinstance(index, (int, float)):
                raise TypeError("Sample indices must be integers.")

            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("Sample values must be numeric.")

            validated_samples.append([index, value])

        return validated_samples

    @property
    def indices(self) -> list[int | float]:
        """Return the indices of all samples."""
        return [sample[0] for sample in self.samples]

    @property
    def values(self) -> list[int | float]:
        """Return the values of all samples."""
        return [sample[1] for sample in self.samples]

    def __len__(self) -> int:
        """Return the number of samples in the signal."""
        return len(self.samples)

    def __iter__(self):
        """Iterate over the samples"""
        return iter(self.samples)

    def __repr__(self):
        "Represtation of the signal"
        return (
            f"Signal(name={self.name!r}, "
            f"signal_type={self.signal_type!r}, "
            f"is_periodic={self.is_periodic!r}, "
            f"num_samples={len(self)})"
        )
