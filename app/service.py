from app.schema import CreateOrderRequest, Order

orders = []

def create_order(request: CreateOrderRequest):
    order = Order(id=len(orders) + 1, product_id=request.product_id, quantity=request.quantity)
    orders.append(order)
    return order

def list_orders():
    return orders

__all__ = ["create_order", "list_orders"]