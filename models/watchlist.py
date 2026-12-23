
from datetime import datetime

from database import db


class Watchlist(db.Model):

    __tablename__ = "watchlists"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    stock_id = db.Column(
        db.Integer,
        db.ForeignKey("stocks.id"),
        nullable=False,
        index=True
    )

    added_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "stock_id",
            name="unique_user_watchlist_stock"
        ),
    )

    def __repr__(self):
        return f"<Watchlist user={self.user_id}, stock={self.stock_id}>"
