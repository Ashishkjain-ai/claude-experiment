from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., gt=0)
    description: str = Field(default="", max_length=1000)
    stock: int = Field(..., ge=0)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    price: float | None = Field(default=None, gt=0)
    description: str | None = Field(default=None, max_length=1000)
    stock: int | None = Field(default=None, ge=0)


class ProductResponse(ProductBase):
    id: int

    model_config = {"from_attributes": True}
