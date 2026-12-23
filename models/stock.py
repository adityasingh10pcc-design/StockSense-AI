
from datetime import datetime

from database import db


class Stock(db.Model):

    __tablename__ = "stocks"

    id = db.Column(db.Integer, primary_key=True)

    symbol = db.Column(
        db.String(20),
        nullable=False,
        index=True
    )

    company_name = db.Column(
        db.String(150),
        nullable=False
    )

    exchange = db.Column(
        db.String(10),
        nullable=False
    )

    sector = db.Column(
        db.String(100)
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint(
            "symbol",
            "exchange",
            name="unique_stock_exchange"
        ),
    )

    def __repr__(self):
        return f"<Stock {self.symbol} - {self.exchange}>"
