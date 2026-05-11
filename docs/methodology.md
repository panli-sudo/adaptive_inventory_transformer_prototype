
# Methodology

## Objective

Evaluate whether disruption-aware temporal features improve short-term demand forecasting.

## Experimental Pipeline

1. Generate synthetic demand series
2. Inject disruption periods
3. Engineer lag and rolling features
4. Train baseline regression model
5. Train event-aware gradient boosting model
6. Compare forecasting accuracy

## Baseline

Linear Regression using:
- lag_1
- lag_7
- rolling_mean_7

## Improved Model

Gradient Boosting Regressor using:
- lag_1
- lag_7
- rolling_mean_7
- disruption indicator

## Metrics

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## Reproducibility

Fixed random seeds are used for deterministic experiments.
