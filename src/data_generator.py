
"""Synthetic disruption-aware demand generator."""

import numpy as np
import pandas as pd


def generate_data(n_days=365, seed=42):
    np.random.seed(seed)

    days = np.arange(n_days)

    seasonal = 20 * np.sin(days / 30)
    trend = days * 0.05

    disruptions = np.zeros(n_days)

    disruption_periods = [(80, 100), (200, 215), (300, 320)]

    for start, end in disruption_periods:
        disruptions[start:end] = 1

    noise = np.random.normal(0, 5, n_days)

    demand = 100 + seasonal + trend + (disruptions * 40) + noise

    df = pd.DataFrame({
        "day": days,
        "demand": demand,
        "disruption": disruptions
    })

    return df
