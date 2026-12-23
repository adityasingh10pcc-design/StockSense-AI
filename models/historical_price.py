
from datetime import datetime

from database import db


class HistoricalPrice(db.Model):

    __tablename__ = "historical_prices"

    id = db.Column(db.Integer, primary_key=True)

    stock_id = db.Column(
        db.Integer,
        db.ForeignKey("stocks.id"),
        nullable=False,
        index=True
    )

    date = db.Column(
        db.Date,
        nullable=False,
        index=True
    )

    open_price = db.Column(db.Float, nullable=False)

    high_price = db.Column(db.Float, nullable=False)

    low_price = db.Column(db.Float, nullable=False)

    close_price = db.Column(db.Float, nullable=False)

    volume = db.Column(db.BigInteger, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint(
            "stock_id",
            "date",
            name="unique_stock_price_date"
        ),
    )

    def __repr__(self):
        return f"<HistoricalPrice {self.stock_id} - {self.date}>"
