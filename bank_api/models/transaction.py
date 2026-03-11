from db import db
from datetime import datetime
from models.account import Account
class Transaction(db.Model):
    __tablename__="transactions"

    id = db.Column(db.Integer, primary_key=True)
    account_no = db.Column(
        db.Integer,
        db.ForeignKey("accounts.account_no"),
        nullable=False
    )
    transaction_type = db.Column(db.String(20), nullable=False)  # Deposit / Withdraw
    amount = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship
    account = db.relationship("Account", backref="transactions")

    def __repr__(self):
        return f"<Transaction {self.transaction_type} {self.amount}>"
