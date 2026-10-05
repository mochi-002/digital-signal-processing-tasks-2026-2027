"""
Signal Plots
- Builds the figure that shows the selected signals, it does not draw on the page itself.
- Receives signals and returns a figure, it does not know where the signals came from.
- Every signal is drawn on the same axes with its own color and a legend entry,
  so two or more signals can be compared at the same time.
- Responsible for:
    - The continuous view (points connected by a line)
    - The discrete view (a stem for each sample)
    - Titles, axis labels, grid and legend
"""

import matplotlib.pyplot as plt


def create_continuous_plot(signals):
    # TODO: Implement continuous plot creation
    pass


def create_discrete_plot(signals):
    # TODO: Implement discrete plot creation
    pass
