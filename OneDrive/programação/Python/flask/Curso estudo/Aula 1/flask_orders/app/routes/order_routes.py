from flask import Blueprint, render_template, request, redirect, url_for
from app.services.order_service import list_orders, add_order, get_order, edit_order, remove_order

order_bp = Blueprint("orders", __name__)

@order_bp.route("/")
def home():
    orders = list_orders()
    return render_template("orders.html", orders=orders)

@order_bp.route("/orders/new", methods=["GET", "POST"])
def new_order():
    if request.method == "POST":
        customer_name = request.form["customer_name"]
        description = request.form["description"]
        add_order(customer_name, description)
        return redirect(url_for("orders.home"))
    return render_template("order_form.html")

@order_bp.route("/orders/edit/<int:order_id>", methods=["GET", "POST"])
def edit_order_view(order_id):
    order = get_order(order_id)
    if request.method == "POST":
        customer_name = request.form["customer_name"]
        description = request.form["description"]
        edit_order(order_id, customer_name, description)
        return redirect(url_for("orders.home"))
    return render_template("order_form.html", order=order)

@order_bp.route("/orders/delete/<int:order_id>")
def delete_order_view(order_id):
    remove_order(order_id)
    return redirect(url_for("orders.home"))
