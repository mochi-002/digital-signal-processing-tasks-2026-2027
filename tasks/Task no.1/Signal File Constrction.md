# Signal File Format

The file will contain the signal samples in either the **time domain** or the **frequency domain**.

## File Structure

The file should follow this format:

```text
[SignalType]       // Time → 0 / Frequency → 1
[IsPeriodic]       // Takes 0 or 1
[N1]               // Number of samples or frequencies to follow
```

The remaining rows depend on the selected signal type.

* **Time Domain (`SignalType = 0`):** Each row contains the sample index followed by the sample amplitude, separated by a space.

  ```text
  [SampleIndex] [SampleAmplitude]
  ```

* **Frequency Domain (`SignalType = 1`):** Each row contains the frequency, amplitude, and phase shift, separated by spaces.

  ```text
  [Frequency] [Amplitude] [PhaseShift]
  ```

The number of data rows must equal `N1`.

## Example File

The following example represents a time-domain signal with four samples:

```text
0
0
4
0 1
1 2
2 3
3 4
```

**Explanation:**

* `0`: The signal is in the time domain.
* `0`: The signal is not periodic.
* `4`: The signal contains four samples.
* `0 1`: Sample index `0`, amplitude `1`.
* `1 2`: Sample index `1`, amplitude `2`.
* `2 3`: Sample index `2`, amplitude `3`.
* `3 4`: Sample index `3`, amplitude `4`.
