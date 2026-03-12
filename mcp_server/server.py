import sys
from pathlib import Path

# So "app" is found when running: python mcp_server/server.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mcp.server.fastmcp import FastMCP
from app.schema import CreateOrderRequest, Order
from app.service import create_order, list_orders
from typing import List

mcp = FastMCP("order-mcp-server")


@mcp.tool()
def create_order_tool(product_id: int, quantity: int) -> Order:
    """
    Create a new order.

    Args:
        product_id: The product ID to order.
        quantity: The quantity to order.

    Returns:
        Order: The created order.
    """
    request = CreateOrderRequest(product_id=product_id, quantity=quantity)
    return create_order(request)

@mcp.tool()
def list_orders_tool() -> List[Order]:
    """
    List all orders.

    Returns:
        List[Order]: The list of orders.
    """
    return list_orders()


if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run()