
from database import db
from models.stock import Stock
from services.stock_data import STOCK_DATA


def seed_stocks():

    for stock_info in STOCK_DATA:

        existing_stock = Stock.query.filter_by(
            symbol=stock_info["symbol"],
            exchange=stock_info["exchange"]
        ).first()

        if existing_stock is None:

            new_stock = Stock(
                symbol=stock_info["symbol"],
                company_name=stock_info["company_name"],
                exchange=stock_info["exchange"],
                sector=stock_info["sector"]
            )

            db.session.add(new_stock)

    db.session.commit()

    print("Stock data added successfully!")
