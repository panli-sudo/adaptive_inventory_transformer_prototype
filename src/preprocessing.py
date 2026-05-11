
"""Feature engineering utilities."""

import pandas as pd


def create_features(df):
    data = df.copy()

    data["lag_1"] = data["demand"].shift(1)
    data["lag_7"] = data["demand"].shift(7)
    data["rolling_mean_7"] = data["demand"].rolling(7).mean()

    data = data.dropna().reset_index(drop=True)

    return data
