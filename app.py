
import click

from flask import Flask, render_template
from flask_migrate import Migrate

from config import Config
from database import db

import models

from controllers.stock_controller import stock_bp
from controllers.price_controller import price_bp

from services.seed_service import seed_stocks
from services.market_data_service import fetch_and_store_historical_prices


from ml.prediction_pipeline import run_prediction_pipeline


def create_app():

    # Create Flask application
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Initialize migrations
    Migrate(app, db)

    # Register stock API
    app.register_blueprint(
        stock_bp,
        url_prefix="/api/stocks"
    )

    # Register price API
    app.register_blueprint(
        price_bp,
        url_prefix="/api/prices"
    )

    # Home page
    @app.route("/")
    def home():
        return render_template("index.html")

    # Command to add initial stocks to database
    @app.cli.command("seed-stocks")
    def seed_stocks_command():
        seed_stocks()

    # Command to fetch historical stock prices
    @app.cli.command("fetch-prices")
    @click.argument("stock_id", type=int)
    @click.option("--period", default="1y")
    def fetch_prices_command(stock_id, period):

        try:
            records_added = fetch_and_store_historical_prices(
                stock_id,
                period
            )

            print(
                f"Successfully added {records_added} price records."
            )

        except Exception as error:
            print(f"Error fetching stock prices: {error}")

        
    # Temporary route to test the ML pipeline
    @app.route("/test-ml/<int:stock_id>")
    def test_ml(stock_id):

        try:
            results = run_prediction_pipeline(stock_id)

            return {
                "stock_id": results["stock_id"],
                "price_metrics": results["price_metrics"],
                "direction_metrics": results["direction_metrics"]
            }

        except Exception as error:
            return {"error": str(error)}, 500


    return app


# Run application
if __name__ == "__main__":

    app = create_app()

    app.run(debug=True)
