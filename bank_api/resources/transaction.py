from flask_smorest import Blueprint
from flask.views import MethodView
from db import db
from models.account import Account
from models.transaction import Transaction
from schemas.transaction_schema import TransactionSchema

transaction_blp = Blueprint(
    "transactions",
    __name__,
    description="Deposit and Withdraw operations"
)


# -----------------------
# DEPOSIT
# -----------------------

@transaction_blp.route("/deposit")
class Deposit(MethodView):

    @transaction_blp.arguments(TransactionSchema)
    def post(self, data):

        account = Account.query.get(data["account_no"])

        if not account:
            return {"message": "Account not found"}, 404

        account.balance += data["amount"]

        txn = Transaction(
            account_no=account.account_no,
            transaction_type="Deposit",
            amount=data["amount"]
        )

        db.session.add(txn)
        db.session.commit()

        return {
            "message": "Deposit successful",
            "balance": account.balance
        }


# -----------------------
# WITHDRAW
# -----------------------

@transaction_blp.route("/withdraw")
class Withdraw(MethodView):

    @transaction_blp.arguments(TransactionSchema)
    def post(self, data):

        account = Account.query.get(data["account_no"])

        if not account:
            return {"message": "Account not found"}, 404

        if account.balance < data["amount"]:
            return {"message": "Insufficient balance"}, 400

        account.balance -= data["amount"]

        txn = Transaction(
            account_no=account.account_no,
            transaction_type="Withdraw",
            amount=data["amount"]
        )

        db.session.add(txn)
        db.session.commit()

        return {
            "message": "Withdraw successful",
            "balance": account.balance
        }


# -----------------------
# ⭐ GET ALL TRANSACTIONS
# -----------------------

@transaction_blp.route("/transactions")
class TransactionList(MethodView):

    @transaction_blp.response(200, TransactionSchema(many=True))
    def get(self):

        return Transaction.query.all() 