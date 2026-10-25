# Task 3 — Frequency Domain

Add a menu named **Frequency Domain** to your framework that includes the following features:

1. **Fourier Transform**
   - Apply the Fourier Transform to any input signal.
   - Ask the user to enter the sampling frequency in Hz.
   - Display the frequency versus amplitude relation, with the amplitude normalized between 0 and 1.
   - Display the frequency versus phase relation.

2. **Dominant Frequencies**
   - Display the dominant frequencies, defined as frequencies with amplitudes greater than 0.5.

3. **Modify Signal Components**
   - Allow the user to modify the amplitude and phase of the signal components.

4. **Remove DC Component**
   - Allow the user to remove the DC component, i.e., remove \(F(0)\).

5. **Signal Reconstruction**
   - Allow the user to reconstruct the signal using the Inverse Discrete Fourier Transform (IDFT).

---

**Hint:** Due to the high similarity between the DFT and IDFT, try to implement both using one smart piece of code! 😉
