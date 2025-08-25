from app.extensions import db
from app.models import Order

def get_all_orders():
    return Order.query.all()

def get_order_by_id(order_id):
    return Order.query.get(order_id)

def create_order(customer_name, description):
    new_order = Order(customer_name=customer_name, description=description)
    db.session.add(new_order)
    db.session.commit()
    return new_order

def update_order(order_id, customer_name, description):
    order = get_order_by_id(order_id)
    if order:
        order.customer_name = customer_name
        order.description = description
        db.session.commit()
    return order

def delete_order(order_id):
    order = get_order_by_id(order_id)
    if order:
        db.session.delete(order)
        db.session.commit()
