from core.signal import Signal


def readFile(filePath: str) -> Signal:
    with open(filePath, "r") as file:
        lines = file.readlines()

    signal_type = bool(int(lines[0].strip()))
    signal_periodic = bool(int(lines[1].strip()))
    number_of_samples = int(lines[2].strip())
    samples: list[list[int | float | complex]] = []

    for i in range(3, 3 + number_of_samples):
        content = lines[i].strip().split(" ")
        has_third = len(content) > 2 and content[2].strip() != ""
        if signal_type:
            samples.append(
                [
                    float(content[2]) if has_third else float(len(samples)),
                    float(content[0]),
                    float(content[1]),
                ]
            )
        else:
            samples.append([float(content[0]), float(content[1])])

    return Signal(signal_type, signal_periodic, samples)
