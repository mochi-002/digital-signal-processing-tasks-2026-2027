# Task 1

> assigned to @mochi-002 & @yurachhii

## Build your framework for Signal processing

### Add to it the following features

1. The ability to **read samples** of a signal from a **txt** file and **display** it in both **continuous and discrete representations**.
2. Add to your framework the **menu Arithmetic Operations** that includes the following items:
    1. *Addition*: add input signals (any number) and display the resulting signal.
    2. *Multiplication*: multiply a signal by a constant value to amplify or reduce the signal amplitude. (If constant equals -1, then signal will be inverted).
3. Your framework should have the ability to **display two signals at same time**.

## Submission Checklist

### 1. Signal Input & File Handling

- [x] Can read signal samples from a `.txt` file.
- [x] `.txt` file format is handled correctly.
- [x] Loaded samples are converted into the correct signal representation.
- [x] Signal name / information is preserved or displayed clearly.
- [x] Invalid or empty files are handled without crashing the framework.

### 2. Signal Visualization

- [x] Signal can be displayed as a **continuous representation**.
- [x] Signal can be displayed as a **discrete representation**.
- [x] Continuous and discrete plots have clear axes / labels.
- [x] Plots correctly represent the loaded samples.
- [x] No unnecessary Matplotlib figures remain open after Streamlit reruns.

### 3. Arithmetic Operations Menu

- [x] **Arithmetic Operations** exists as a menu in the UI.
- [x] Menu is accessible and clearly visible.
- [x] Operations are separated from the core signal-processing logic.

### 4. Addition

- [x] Can select **2 or more input signals**.
- [x] Can add **any number of signals**, not only two.
- [x] Signals are added sample-by-sample correctly.
- [x] Resulting signal is displayed.
- [x] Resulting signal can be displayed continuously.
- [x] Resulting signal can be displayed discretely.
- [ ] Handles incompatible signal lengths appropriately.

### 5. Multiplication

- [x] Can select a signal.
- [x] Can enter a **constant value**.
- [x] Signal is multiplied by the constant correctly.
- [x] Positive constant amplifies/reduces the amplitude correctly.
- [x] `constant = -1` correctly inverts the signal.
- [x] Resulting signal is displayed.

### 6. Two Signals at the Same Time

- [ ] Can select/load **two signals simultaneously**.
- [ ] Both signals are visible at the same time.
- [ ] Their representations are distinguishable.
- [ ] Continuous representation works for both signals.
- [ ] Discrete representation works for both signals.
- [ ] Legends/names clearly identify each signal.
- [ ] Displaying two signals does not break the single-signal case.

### 7. UI / Framework

- [x] UI is clean and understandable.
- [x] Upload/input controls work correctly.
- [x] Arithmetic Operations menu works without errors.
- [x] Operation results update correctly after changing inputs.
- [x] No unnecessary UI elements remain.
- [x] No debug/test code is visible in the final UI.
- [x] No `print()` debugging output remains.
- [x] No obvious typos in labels/messages.

### 8. Testing

- [x] Addition has been tested.
- [x] Addition with 2 signals works.
- [x] Addition with 3+ signals works.
- [x] Multiplication with a positive constant works.
- [x] Multiplication with a fraction works.
- [x] Multiplication with `-1` works.
- [x] Signal loading from `.txt` works.
- [ ] Single-signal display works.
- [ ] Two-signal display works.
- [ ] Tests pass successfully.

### 10. Git / GitHub Before Submission

- [ ] Working on the correct feature branch.
- [x] `main` is not modified directly.
- [x] No accidental `.vscode/` files.
- [x] No `__pycache__/`.
- [x] No unnecessary generated files.
- [x] `requirements.txt` is up to date.
- [ ] README explains how to run the framework.
- [x] All changes are committed.
- [x] Commit messages are meaningful.
- [x] Branch is pushed to GitHub.
- [x] PR targets `main`.
- [x] PR description explains what was implemented.
- [x] All task requirements are explicitly covered in the PR.
