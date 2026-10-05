"""Reading and Writing signals from/to files."""

from core.signal import Signal


def read_signal_from_text(text, name=None):
    """
    Read a signal from a text and return its samples.
    Streamlit send the uploadde files as texts not file
    """
    lines = text.splitlines()

    if len(lines) < 3:
        raise ValueError("Invalid signal file: missing header.")

    try:
        signal_type = int(lines[0])
        periodic = int(lines[1])
        number_of_samples = int(lines[2])
    except ValueError:
        raise ValueError(
            "Invalid signal header: signal type, periodic flag, "
            "and number of samples must be integers."
        )

    sample_lines = lines[3:]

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
        is_periodic=bool(periodic),
        samples=samples,
    )


def read_signal_from_file(file_path):
    with open(file_path, "r") as file:
        text = file.read

    name = file_path.split("/")[-1]

    return read_signal_from_text(text, name)


# def read_signal_from_file(file_path):
#     """Read a signal from a file and return its samples."""
#     file_lines = []
#     samples = []

#     with open(file_path, "r") as file:
#         for line in file.readlines():
#             file_lines.append(line)

#         signal_type = int(file_lines[0])
#         periodic = int(file_lines[1])
#         number_of_samples = int(file_lines[2])

#         for i in range(3, 3 + number_of_samples):
#             samples.append(tuple(map(float, file_lines[i].split())))

#     return Signal(
#         name=file_path.split("/")[-1].split(".")[0],
#         signal_type=signal_type,
#         is_periodic=bool(periodic),
#         samples=samples,
#     )


def write_signal_to_file(signal, file_path):
    """Write a signal to a file."""
    with open(file_path, "w") as file:
        file.write(f"{signal.signal_type}\n")
        file.write(f"{int(signal.is_periodic)}\n")
        file.write(f"{signal.number_of_samples}\n")
        for sample in signal.samples:
            file.write(f"{sample[0]} {sample[1]}\n")
