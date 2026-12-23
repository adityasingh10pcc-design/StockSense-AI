
from flask import Blueprint, jsonify

from services.stock_service import (
    fetch_all_stocks,
    fetch_stock_details,
    search_stock
)


stock_bp = Blueprint("stocks", __name__)


@stock_bp.route("/", methods=["GET"])
def get_stocks():

    stocks = fetch_all_stocks()

    stock_list = []

    for stock in stocks:

        stock_list.append({
            "id": stock.id,
            "symbol": stock.symbol,
            "company_name": stock.company_name,
            "exchange": stock.exchange,
            "sector": stock.sector
        })

    return jsonify(stock_list)


@stock_bp.route("/<int:stock_id>", methods=["GET"])
def get_stock(stock_id):

    stock = fetch_stock_details(stock_id)

    if stock is None:
        return jsonify({"error": "Stock not found"}), 404

    return jsonify({
        "id": stock.id,
        "symbol": stock.symbol,
        "company_name": stock.company_name,
        "exchange": stock.exchange,
        "sector": stock.sector
    })


@stock_bp.route("/search", methods=["GET"])
def search():

    from flask import request

    symbol = request.args.get("symbol", "")
    exchange = request.args.get("exchange", "")

    stock = search_stock(symbol, exchange)

    if stock is None:
        return jsonify({"error": "Stock not found"}), 404

    return jsonify({
        "id": stock.id,
        "symbol": stock.symbol,
        "company_name": stock.company_name,
        "exchange": stock.exchange,
        "sector": stock.sector
    })
