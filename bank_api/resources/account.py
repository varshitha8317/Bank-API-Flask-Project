from flask_smorest import Blueprint
from flask.views import MethodView
from db import db
from models.account import Account
from models.customer import Customer
from schemas.account_schema import AccountSchema

account_blp = Blueprint("accounts", __name__, description="Account operations")


@account_blp.route("/accounts")
class AccountList(MethodView):

    # CREATE ACCOUNT
    @account_blp.arguments(AccountSchema)
    @account_blp.response(201, AccountSchema)
    def post(self, data):

        customer = Customer.query.get(data["customer_id"])

        if not customer:
            return {"message": "Customer not found"}, 404

        account = Account(
            customer_id=data["customer_id"],
            account_type=data["account_type"],
            balance=0.0
        )

        db.session.add(account)
        db.session.commit()

        return account

    # ⭐ GET ALL ACCOUNTS
    @account_blp.response(200, AccountSchema(many=True))
    def get(self):
        return Account.query.all()


@account_blp.route("/accounts/<int:account_no>")
class AccountByID(MethodView):

    @account_blp.response(200, AccountSchema)
    def get(self, account_no):

        return Account.query.get_or_404(account_no)