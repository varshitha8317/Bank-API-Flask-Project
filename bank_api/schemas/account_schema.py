from marshmallow import Schema,fields

class AccountSchema(Schema):
    account_no = fields.Int (dump_only=True)
    customer_id = fields.Int(required=True)
    account_type = fields.Str(required=True)
    balance = fields.Float(dump_only=True)