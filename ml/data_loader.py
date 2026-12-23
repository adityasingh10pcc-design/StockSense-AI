
import pandas as pd

from models.historical_price import HistoricalPrice


def load_stock_data(stock_id):

    # Retrieve historical prices from the database
    records = HistoricalPrice.query.filter_by(
        stock_id=stock_id
    ).order_by(
        HistoricalPrice.date.asc()
    ).all()

    # Check whether data exists
    if not records:
        raise ValueError("No historical data found for this stock.")

    # Convert database records into a dictionary
    data = []

    for record in records:
        data.append({
            "date": record.date,
            "open": record.open_price,
            "high": record.high_price,
            "low": record.low_price,
            "close": record.close_price,
            "volume": record.volume
        })

    # Convert dictionary data into a DataFrame
    df = pd.DataFrame(data)

    return df
