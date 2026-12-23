
import yfinance as yf

from database import db
from models.stock import Stock
from models.historical_price import HistoricalPrice


def fetch_and_store_historical_prices(stock_id, period="5y"):

    # Find the stock in our database
    stock = db.session.get(Stock, stock_id)

    if stock is None:
        raise ValueError("Stock not found.")

    # Select the correct Yahoo Finance symbol
    if stock.symbol == "TATAMOTORS":
        ticker_symbol = "TMPV.NS"

    elif stock.exchange == "NSE":
        ticker_symbol = stock.symbol + ".NS"

    elif stock.exchange == "BSE":
        ticker_symbol = stock.symbol + ".BO"

    else:
        raise ValueError("Unsupported stock exchange.")

    # Fetch historical market data
    ticker = yf.Ticker(ticker_symbol)

    historical_data = ticker.history(
        period=period,
        auto_adjust=False
    )

    if historical_data.empty:
        raise ValueError("No historical data available.")

    # Save historical prices in our database
    records_added = 0

    for date, row in historical_data.iterrows():

        price_date = date.date()

        existing_record = HistoricalPrice.query.filter_by(
            stock_id=stock.id,
            date=price_date
        ).first()

        if existing_record is None:

            new_record = HistoricalPrice(
                stock_id=stock.id,
                date=price_date,
                open_price=float(row["Open"]),
                high_price=float(row["High"]),
                low_price=float(row["Low"]),
                close_price=float(row["Close"]),
                volume=int(row["Volume"])
            )

            db.session.add(new_record)
            records_added += 1

    db.session.commit()

    return records_added
