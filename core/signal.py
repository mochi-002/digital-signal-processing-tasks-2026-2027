class Signal:
    """
    Represents a signal and its samples.

    A signal can be either analog or digital, and can be
    either periodic or non-periodic.

    Attributes:
        name: The name of the signal.
        signal_type: The type of the signal (analog or digital).
        is_periodic: True if the signal is periodic, otherwise False.
        samples: A list of [index, value] pairs representing the signal.
    """

    def __init__(
        self,
        samples,
        name=None,
        signal_type=None,
        is_periodic=False,
    ):
        self.name = name
        self.signal_type = signal_type 
        self.is_periodic = is_periodic
        self.samples = samples

    @property
    def indices(self):
        """Return the indices of all samples."""
        return [sample[0] for sample in self.samples]

    @property
    def values(self):
        """Return the values of all samples."""
        return [sample[1] for sample in self.samples]

    def __len__(self):
        """Return the number of samples in the signal."""
        return len(self.samples)
