# Task 2

## 1. Arithmetic Operations

Add to your framework the menu **Arithmetic Operations** that includes the following items:

1. **Subtraction:** Subtract input signals and display the resulting signal.

2. **Squaring:** Square a signal and display the resulting signal.

3. **Normalization:** Normalize the signal from `-1` to `1` or from `0` to `1`, depending on the user's choice.

4. **Accumulation:** Accumulate the input signal according to the following formula:

   $$
   y(n) = \sum_{k=-\infty}^{n} x(k)
   $$

## 2. Signal Quantization

The application should be able to quantize an input signal (its samples).

1. Ask the user to specify either:

   * The required number of quantization levels, or
   * The number of bits available.

2. If the user specifies the number of bits, the application should calculate the corresponding number of quantization levels.

3. Display the following results:

   * The quantized signal.
   * The quantization error.
   * The encoded signal.

   Display these results alongside one another for comparison.
