from db import db
from models.customer import Customer

class Account(db.Model):
    __tablename__="accounts"

    account_no=db.Column(db.Integer,primary_key=True)
    customer_id=db.Column(db.Integer,db.ForeignKey("customers.id"),nullable=False)
    account_type=db.Column(db.String(20),nullable=False)
    balance=db.Column(db.Float,nullable=False,default=0.0)
    

    customer=db.relationship("Customer",backref="accounts")

    def __repr__(self):
        return f"<Account {self.account_no}-Balance {self.balance}>"

