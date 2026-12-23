
from repositories.stock_repository import (
    get_all_stocks,
    get_stock_by_id,
    get_stock_by_symbol
)


def fetch_all_stocks():

    stocks = get_all_stocks()

    return stocks


def fetch_stock_details(stock_id):

    stock = get_stock_by_id(stock_id)

    if stock is None:
        return None

    return stock


def search_stock(symbol, exchange):

    if not symbol or not exchange:
        return None

    stock = get_stock_by_symbol(
        symbol.strip(),
        exchange.strip()
    )

    return stock
