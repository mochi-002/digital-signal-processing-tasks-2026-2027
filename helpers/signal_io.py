"""Reading and Writing signals from/to files."""

from core.signal import Signal


def read_signal(text, name=None):
    """
    Read a signal from a text and return its samples.
    Streamlit send the uploadde files as texts not file
    """
    lines = text.splitlines()

    if len(lines) < 3:
        raise ValueError("Invalid signal file: missing header.")

    try:
        signal_type = "analog" if int(lines[0]) == 0 else "digital"
        periodic = int(lines[1])
        number_of_samples = int(lines[2])
    except ValueError:
        raise ValueError(
            "Invalid signal header: signal type, periodic flag, "
            "and number of samples must be integers."
        )

    samples = []

    for i in range(3, 3 + number_of_samples):
        parts = lines[i].split()

        try:
            index = float(parts[0])
            value = float(parts[1])
        except ValueError:
            raise ValueError(
                f"Invalid sample at line {i + 1}: " "index and value must be numbers."
            )

        samples.append([index, value])

    return Signal(
        name=name,
        signal_type=signal_type,
        is_periodic=periodic,
        samples=samples,
    )


def read_signal_from_file(file_path):
    with open(file_path, "r") as file:
        text = file.read()

    name = file_path.split("/")[-1].split(".")[0]

    return read_signal(text, name)


def signal_to_text(signal):
    """Convert a Signal object to the required text file format."""
    lines = [
        str(signal.signal_type),
        str(signal.is_periodic),
        str(len(signal.samples)),
    ]

    for index, value in signal.samples:
        lines.append(f"{index} {value}")

    return "\n".join(lines) + "\n"
