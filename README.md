# Digital Signal Processing (DSP)

A Python project for the weekly DSP tasks. It has two parts:

- **An interactive app** (`app.py` + `ui/`) for loading signals, applying operations and plotting the results.
- **Per-task notebooks** (`tests/`) that run each operation and check it against the expected output files provided by the TAs.

> Course rules, grading and late policy: see [REQUIREMENTS.md](REQUIREMENTS.md).

---

## Project Structure

| Path | Description |
|---|---|
| `app.py` | Entry point of the app. |
| `core/` | The core logic, independent of the UI. `signal.py` defines the `Signal` class (`.indices`, `.values`), and `operations/` holds the signal operations (e.g. `arithmetic.py` for addition and multiplication). |
| `helpers/` | Supporting code: reading signal files (`signal_io.py`), handling uploads (`upload.py`), app session state (`session.py`), running operations from the app (`operations.py`) and test utilities (`test_helper.py`). |
| `ui/` | The app interface: sidebar, operations menu, plots and a debug view. |
| `data/` | Sample signal files for trying the app. |
| `tasks/` | Material for each task in its own folder (`Task no.N/`): the task description, `inputs/`, `expected_outputs/` from the TAs, and `test_functions/` provided by the TAs. `instructions.md` holds the general instructions. |
| `tests/` | One notebook per task (`task_1.ipynb`, `task_2.ipynb`) that runs the operations and checks them against the expected outputs. |
| `requirements.txt` | Python dependencies. |
| `REQUIREMENTS.md` | Course rules, grading and late policy. |

---

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Run the App

```bash
streamlit run app.py
```

---

## Run the Task Notebooks

Open a notebook from `tests/` and select the `.venv` kernel. Each notebook follows the same flow:

1. **Setup**: add the project root to `sys.path` and import `helpers` and `core`.
2. **Constants**: paths to the task's inputs and expected outputs.
3. **Load signals**: read the input files into signal objects.
4. **Prepare signals**: apply the operations being tested.
5. **Tests**: compare each result with its expected file.

Example:

```python
result = arithmetic_operations.add_signals([signal_1, signal_2])

SignalSamplesAreEqual(
    "Signal1 + Signal2",
    os.path.join(EXPECTED_DIR, "Signal1+signal2.txt"),
    result.indices,
    result.values,
)
```

A passing test prints `<name> Test case passed successfully`. A failing one says whether the length, indices or values differ.

---

## Task Status

| Task | Description | Status |
|---|---|---|
| 1 | Signal addition and multiplication by a constant | Done |
| 2 | Subtraction, squaring, accumulation, normalization, quantization | In progress |
| 3 to 10 | | Pending |