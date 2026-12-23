
from repositories.price_repository import (
    get_prices_by_stock,
    get_latest_price,
    get_prices_by_date_range
)


def fetch_historical_prices(stock_id):

    prices = get_prices_by_stock(stock_id)

    return prices


def fetch_latest_price(stock_id):

    latest_price = get_latest_price(stock_id)

    if latest_price is None:
        return None

    return latest_price


def fetch_prices_between_dates(stock_id, start_date, end_date):

    if start_date > end_date:
        raise ValueError("Start date cannot be after end date.")

    prices = get_prices_by_date_range(
        stock_id,
        start_date,
        end_date
    )

    return prices


def calculate_average_closing_price(prices):

    if not prices:
        return 0

    total = sum(price.close_price for price in prices)

    average = total / len(prices)

    return round(average, 2)
