
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


FEATURE_COLUMNS = [
    "daily_return",
    "MA_5",
    "MA_10",
    "MA_20",
    "EMA_20",
    "EMA_50",
    "volatility",
    "volume_MA_5",
    "volume_ratio",
    "close_lag_1",
    "close_lag_2",
    "close_lag_3",
    "RSI",
    "MACD",
    "MACD_signal",
    "MACD_histogram",
    "BB_upper",
    "BB_lower",
    "BB_position",
    "momentum_5",
    "momentum_10"
]


def train_price_model(data):

    # Select input features
    X = data[FEATURE_COLUMNS]

    # Select target closing price
    y = data["target_price"]

    # Split data chronologically
    split_index = int(len(data) * 0.8)

    X_train = X.iloc[:split_index]
    X_test = X.iloc[split_index:]

    y_train = y.iloc[:split_index]
    y_test = y.iloc[split_index:]

    # Create the Random Forest model
    model = RandomForestRegressor(
        n_estimators=150,
        random_state=42,
        min_samples_leaf=2
    )

    # Train the model
    model.fit(X_train, y_train)

    # Predict closing prices
    predictions = model.predict(X_test)

    # Calculate model errors
    mae = mean_absolute_error(y_test, predictions)

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    # Calculate a simple baseline:
    # Tomorrow's predicted price = today's closing price
    baseline_predictions = data["close"].iloc[split_index:].values 

    baseline_mae = mean_absolute_error(
        y_test,
        baseline_predictions
    )

    return {
        "model": model,
        "mae": round(mae, 2),
        "rmse": round(rmse, 2),
        "baseline_mae": round(baseline_mae, 2),
        "predictions": predictions,
        "actual_prices": y_test
    }
