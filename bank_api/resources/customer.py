from flask_smorest import Blueprint
from flask.views import MethodView
from db import db
from models.customer import Customer
from schemas.customer_schema import CustomerSchema

customer_blp = Blueprint("customers", __name__, description="Customer operations")


@customer_blp.route("/customers")
class CustomerList(MethodView):

    # CREATE CUSTOMER
    @customer_blp.arguments(CustomerSchema)
    @customer_blp.response(201, CustomerSchema)
    def post(self, data):

        customer = Customer(**data)

        db.session.add(customer)
        db.session.commit()

        return customer

    # ⭐ GET ALL CUSTOMERS
    @customer_blp.response(200, CustomerSchema(many=True))
    def get(self):
        return Customer.query.all()


@customer_blp.route("/customers/<int:customer_id>")
class CustomerById(MethodView):

    @customer_blp.response(200, CustomerSchema)
    def get(self, customer_id):

        return Customer.query.get_or_404(customer_id)