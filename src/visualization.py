
"""Visualization utilities."""

import matplotlib.pyplot as plt


def plot_predictions(y_true, baseline_pred, improved_pred, output_path):
    plt.figure(figsize=(10, 5))

    plt.plot(y_true.values, label="Actual")
    plt.plot(baseline_pred, label="Baseline")
    plt.plot(improved_pred, label="Improved")

    plt.legend()
    plt.title("Forecast Comparison")
    plt.xlabel("Time")
    plt.ylabel("Demand")

    plt.tight_layout()
    plt.savefig(output_path)
