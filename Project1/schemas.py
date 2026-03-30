# schemas.py
from pydantic import BaseModel

# Shared properties
class ProductBase(BaseModel):
    name: str
    description: str
    price: float
    quantity: int

# For creating a product (no ID yet)
class ProductCreate(ProductBase):
    pass

# For updating a product (same fields, optional if you want partial updates)
class ProductUpdate(ProductBase):
    pass

# For returning a product (includes ID)
class ProductResponse(ProductBase):
    id: int

    class Config:
        orm_mode = True  # allows SQLAlchemy models to be returned directly