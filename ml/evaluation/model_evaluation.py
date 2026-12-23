
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    accuracy_score,
    classification_report
)


def evaluate_price_model(actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = mean_squared_error(
        actual,
        predicted
    ) ** 0.5

    return {
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2)
    }


def evaluate_direction_model(actual, predicted):

    accuracy = accuracy_score(
        actual,
        predicted
    )

    report = classification_report(
        actual,
        predicted,
        zero_division=0
    )

    return {
        "accuracy": round(accuracy * 100, 2),
        "classification_report": report
    }

