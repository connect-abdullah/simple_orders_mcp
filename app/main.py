from fastapi import FastAPI
from app.schema import CreateOrderRequest
from app.service import create_order, list_orders
import uvicorn

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.post("/orders")
def create_order(request: CreateOrderRequest):
    """Create a new order"""
    return create_order(request)

@app.get("/orders")
def list_orders():
    """List all orders"""
    return list_orders()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    