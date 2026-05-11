
"""Run reproducible forecasting experiment."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from data_generator import generate_data
from preprocessing import create_features
from baseline import train_baseline
from model import train_improved_model
from evaluation import evaluate
from visualization import plot_predictions

from sklearn.model_selection import train_test_split

FEATURES_BASELINE = ["lag_1", "lag_7", "rolling_mean_7"]
FEATURES_IMPROVED = ["lag_1", "lag_7", "rolling_mean_7", "disruption"]


def main():
    df = generate_data()

    data = create_features(df)

    train_size = int(len(data) * 0.8)

    train = data.iloc[:train_size]
    test = data.iloc[train_size:]

    X_train_base = train[FEATURES_BASELINE]
    X_test_base = test[FEATURES_BASELINE]

    X_train_imp = train[FEATURES_IMPROVED]
    X_test_imp = test[FEATURES_IMPROVED]

    y_train = train["demand"]
    y_test = test["demand"]

    baseline_model = train_baseline(X_train_base, y_train)
    improved_model = train_improved_model(X_train_imp, y_train)

    baseline_pred = baseline_model.predict(X_test_base)
    improved_pred = improved_model.predict(X_test_imp)

    baseline_metrics = evaluate(y_test, baseline_pred)
    improved_metrics = evaluate(y_test, improved_pred)

    print("\nBaseline Metrics")
    print(baseline_metrics)

    print("\nImproved Model Metrics")
    print(improved_metrics)

    output_path = ROOT / "data" / "forecast_plot.png"

    plot_predictions(
        y_test,
        baseline_pred,
        improved_pred,
        output_path
    )

    print(f"\nSaved plot to: {{output_path}}")


if __name__ == "__main__":
    main()
