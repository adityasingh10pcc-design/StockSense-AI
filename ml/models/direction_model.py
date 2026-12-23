
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report
)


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


def train_direction_model(data):

    # Select features and target
    X = data[FEATURE_COLUMNS]
    y = data["target_direction"]

    # Chronological 80/20 split
    split_index = int(len(data) * 0.8)

    X_train = X.iloc[:split_index]
    X_test = X.iloc[split_index:]

    y_train = y.iloc[:split_index]
    y_test = y.iloc[split_index:]

    # Model 1: Random Forest
    rf_model = RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        min_samples_leaf=2,
        class_weight="balanced"
    )

    rf_model.fit(X_train, y_train)

    rf_predictions = rf_model.predict(X_test)

    # Model 2: Logistic Regression
    lr_model = make_pipeline(
        StandardScaler(),
        LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=42
        )
    )

    lr_model.fit(X_train, y_train)

    lr_predictions = lr_model.predict(X_test)

    # Compare model performance
    rf_accuracy = accuracy_score(
        y_test, rf_predictions
    )

    lr_accuracy = accuracy_score(
        y_test, lr_predictions
    )

    rf_balanced = balanced_accuracy_score(
        y_test, rf_predictions
    )

    lr_balanced = balanced_accuracy_score(
        y_test, lr_predictions
    )

    # Print Random Forest results
    print("\nRANDOM FOREST RESULTS")
    print("Accuracy:", round(rf_accuracy * 100, 2))
    print("Balanced accuracy:", round(rf_balanced * 100, 2))
    print(classification_report(
        y_test, rf_predictions, zero_division=0
    ))

    # Print Logistic Regression results
    print("\nLOGISTIC REGRESSION RESULTS")
    print("Accuracy:", round(lr_accuracy * 100, 2))
    print("Balanced accuracy:", round(lr_balanced * 100, 2))
    print(classification_report(
        y_test, lr_predictions, zero_division=0
    ))

    # Select model using balanced accuracy
    if lr_balanced > rf_balanced:
        best_model = lr_model
        best_predictions = lr_predictions
        best_accuracy = lr_accuracy
        best_name = "Logistic Regression"
    else:
        best_model = rf_model
        best_predictions = rf_predictions
        best_accuracy = rf_accuracy
        best_name = "Random Forest"

    print("\nSELECTED MODEL:", best_name)

    return {
        "model": best_model,
        "model_name": best_name,
        "accuracy": round(best_accuracy * 100, 2),
        "predictions": best_predictions,
        "actual_direction": y_test
    }
