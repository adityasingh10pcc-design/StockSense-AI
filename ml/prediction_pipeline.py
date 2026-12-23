
from ml.data_loader import load_stock_data
from ml.features.feature_engineering import create_features

from ml.models.price_model import train_price_model
from ml.models.direction_model import train_direction_model

from ml.evaluation.model_evaluation import (
    evaluate_price_model,
    evaluate_direction_model
)


def run_prediction_pipeline(stock_id):

    # Step 1: Load historical stock data
    data = load_stock_data(stock_id)

    # Step 2: Generate machine learning features
    featured_data = create_features(data)

    # Step 3: Check whether sufficient data exists
    if len(featured_data) < 50:
        raise ValueError(
            "Not enough data to train the models."
        )

    # Step 4: Train price prediction model
    price_results = train_price_model(featured_data)

    # Step 5: Train direction prediction model
    direction_results = train_direction_model(featured_data)

    # Step 6: Evaluate price model
    price_metrics = evaluate_price_model(
        price_results["actual_prices"],
        price_results["predictions"]
    )

    # Step 7: Evaluate direction model
    direction_metrics = evaluate_direction_model(
        direction_results["actual_direction"],
        direction_results["predictions"]
    )

    # Step 8: Return all results
    return {
    "stock_id": stock_id,

    "price_metrics": {
        **price_metrics,
        "baseline_mae": price_results["baseline_mae"]
    },

    "direction_metrics": {
        **direction_metrics,
        "model_name": direction_results["model_name"]
    },

    "price_model": price_results["model"],
    "direction_model": direction_results["model"]
}