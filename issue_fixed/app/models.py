try:
    from pydantic import BaseModel, field_validator
except Exception:
    from pydantic import BaseModel, field_validator

class Item(BaseModel):
    name: str
    quantity: int
    price: float

    @field_validator("quantity")
    def validate_quantity(cls, v):
        if v < 0:
            raise ValueError("Quantity must be positive")
        return v
