from marshmallow import Schema, fields


class TransactionSchema(Schema):
    id = fields.Int(dump_only=True)
    account_no = fields.Int(required=True)
    transaction_type = fields.Str(dump_only=True)
    amount = fields.Float(required=True)
    timestamp = fields.DateTime(dump_only=True)
