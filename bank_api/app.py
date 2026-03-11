from flask import Flask, render_template
from flask_smorest import Api
from db import db


def create_app():

    app = Flask(__name__)

    # ---------------------------
    # API Configuration
    # ---------------------------

    app.config["API_TITLE"] = "Bank API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"

    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

    # ---------------------------
    # Database Configuration
    # ---------------------------

   
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://admin:varsha8317492510@bank-db.c7gwuekgabkb.ap-south-1.rds.amazonaws.com:3306/bank_db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize DB
    db.init_app(app)

    # Initialize API
    api = Api(app)

    # ---------------------------
    # Homepage Route (Frontend)
    # ---------------------------

    @app.route("/")
    def home():
        return render_template("index.html")

    # ---------------------------
    # Import Models
    # ---------------------------

    from models.customer import Customer
    from models.account import Account
    from models.transaction import Transaction

    # Create Tables
    with app.app_context():
        db.create_all()

    # ---------------------------
    # Register API Routes
    # ---------------------------

    from resources.customer import customer_blp
    from resources.account import account_blp
    from resources.transaction import transaction_blp

    api.register_blueprint(customer_blp)
    api.register_blueprint(account_blp)
    api.register_blueprint(transaction_blp)

    return app


# ---------------------------
# Run Application
# ---------------------------

if __name__ == "__main__":

    app = create_app()

    app.run(
        host="0.0.0.0",   # important for EC2 later
        port=5000,
        debug=True
    )