from app.repositories.order_repository import (
    get_all_orders, get_order_by_id, create_order, update_order, delete_order
)

def list_orders():
    return get_all_orders()

def get_order(order_id):
    return get_order_by_id(order_id)

def add_order(customer_name, description):
    if not customer_name or not description:
        raise ValueError("Nome e descrição são obrigatórios")
    return create_order(customer_name, description)

def edit_order(order_id, customer_name, description):
    return update_order(order_id, customer_name, description)

def remove_order(order_id):
    return delete_order(order_id)
