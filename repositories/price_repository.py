
from models.historical_price import HistoricalPrice
from database import db


def get_prices_by_stock(stock_id):
    """
    Retrieve all historical prices for a particular stock.
    """

    prices = HistoricalPrice.query.filter_by(
        stock_id=stock_id
    ).order_by(
        HistoricalPrice.date.asc()
    ).all()

    return prices


def get_latest_price(stock_id):
    """
    Retrieve the latest available closing price.
    """

    latest_price = HistoricalPrice.query.filter_by(
        stock_id=stock_id
    ).order_by(
        HistoricalPrice.date.desc()
    ).first()

    return latest_price


def get_prices_by_date_range(stock_id, start_date, end_date):
    """
    Retrieve historical prices within a date range.
    """

    prices = HistoricalPrice.query.filter(
        HistoricalPrice.stock_id == stock_id,
        HistoricalPrice.date >= start_date,
        HistoricalPrice.date <= end_date
    ).order_by(
        HistoricalPrice.date.asc()
    ).all()

    return prices
