def read_filter_specifications(file_path: str) -> dict:
    specifications = {}

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line or "=" not in line:
                continue

            key, value = line.split("=", 1)

            key = key.strip().lower()
            value = value.strip()

            if key == "filtertype":
                specifications[key] = value.lower()

            elif key in (
                "fs",
                "stopbandattenuation",
                "fc",
                "f1",
                "f2",
                "transitionband",
            ):
                specifications[key] = float(value)

            else:
                raise ValueError(f"Unknown specification: {key}")

    # Validate required fields
    required = {
        "filtertype",
        "fs",
        "stopbandattenuation",
        "transitionband",
    }

    filter_type = specifications.get("filtertype")

    if filter_type in ("low pass", "high pass"):
        required.add("fc")

    elif filter_type in ("band pass", "band stop"):
        required.update(("f1", "f2"))

    else:
        raise ValueError(f"Unsupported filter type: {filter_type}")

    missing = required - specifications.keys()

    if missing:
        raise ValueError(f"Missing specifications: {missing}")

    return specifications
