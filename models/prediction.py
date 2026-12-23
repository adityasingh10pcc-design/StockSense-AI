
from datetime import datetime

from database import db


class Prediction(db.Model):

    __tablename__ = "predictions"

    id = db.Column(db.Integer, primary_key=True)

    stock_id = db.Column(
        db.Integer,
        db.ForeignKey("stocks.id"),
        nullable=False,
        index=True
    )

    predicted_price = db.Column(
        db.Float,
        nullable=False
    )

    predicted_direction = db.Column(
        db.String(10),
        nullable=False
    )

    prediction_date = db.Column(
        db.Date,
        nullable=False
    )

    target_date = db.Column(
        db.Date,
        nullable=False
    )

    model_name = db.Column(
        db.String(100),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Prediction {self.stock_id} - {self.predicted_direction}>"
