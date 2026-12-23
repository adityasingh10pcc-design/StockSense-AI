
from models.stock import Stock
from database import db


def get_all_stocks():
    """
    Retrieve all stocks from the database.
    """

    stocks = Stock.query.order_by(Stock.company_name.asc()).all()

    return stocks


def get_stock_by_id(stock_id):
    """
    Retrieve a stock using its unique ID.
    """

    stock = Stock.query.get(stock_id)

    return stock


def get_stock_by_symbol(symbol, exchange):
    """
    Retrieve a stock using its symbol and exchange.
    """

    stock = Stock.query.filter_by(
        symbol=symbol.upper(),
        exchange=exchange.upper()
    ).first()

    return stock
