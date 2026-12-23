
from flask import Blueprint, jsonify

from datetime import datetime

from services.price_service import (
    fetch_historical_prices,
    fetch_latest_price,
    fetch_prices_between_dates
)


price_bp = Blueprint("prices", __name__)


@price_bp.route("/<int:stock_id>", methods=["GET"])
def get_historical_prices(stock_id):

    prices = fetch_historical_prices(stock_id)

    price_list = []

    for price in prices:

        price_list.append({
            "date": price.date.isoformat(),
            "open": price.open_price,
            "high": price.high_price,
            "low": price.low_price,
            "close": price.close_price,
            "volume": price.volume
        })

    return jsonify(price_list)


@price_bp.route("/<int:stock_id>/latest", methods=["GET"])
def get_latest_stock_price(stock_id):

    price = fetch_latest_price(stock_id)

    if price is None:
        return jsonify({"error": "Price data not found"}), 404

    return jsonify({
        "date": price.date.isoformat(),
        "close": price.close_price
    })


@price_bp.route("/<int:stock_id>/range", methods=["GET"])
def get_prices_by_range(stock_id):

    from flask import request

    start_date = request.args.get("start")
    end_date = request.args.get("end")

    try:
        start_date = datetime.strptime(
            start_date, "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        prices = fetch_prices_between_dates(
            stock_id,
            start_date,
            end_date
        )

    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid date range. Use YYYY-MM-DD."
        }), 400

    price_list = []

    for price in prices:

        price_list.append({
            "date": price.date.isoformat(),
            "close": price.close_price
        })

    return jsonify(price_list)
