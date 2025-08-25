from marshmallow import Schema, fields

class OrderSchema(Schema):
    id = fields.Int(required=True)
    customer_name = fields.Str(required=True)
    product_name = fields.Str(required=True)
    quantity = fields.Int(required=True)
    price = fields.Float(required=True)
    order_date = fields.DateTime(required=True)