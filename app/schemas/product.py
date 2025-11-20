from pydantic import BaseModel, Field
from typing import Optional

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, description='Nombre del producto')
    description: Optional[str] = Field(None, description='Descripcion del producto')
    price: float = Field(..., gt=0, description='Precio del producto (debe ser mayor a 0)')
    quantity: int = Field(..., ge=0, description='Cantidad disponible (no puede ser negativa)')

class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    price: Optional[float] =  Field(None, gt=0)
    quantity: Optional[int] = Field(None, ge=0)

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes=True