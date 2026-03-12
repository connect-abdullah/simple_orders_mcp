from pydantic import BaseModel

class CreateOrderRequest(BaseModel):
    product_id: int
    quantity: int


class Order(BaseModel):
    id: int
    product_id: int
    quantity: int