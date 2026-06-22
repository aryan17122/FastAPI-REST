from pydantic import BaseModel, Field


# Request DTO for Create API
class ProductCreate(BaseModel):

    id: int

    name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str

    price: float = Field(gt=0)

    quantity: int = Field(ge=0)


# Request DTO for Update API
class ProductUpdate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str

    price: float = Field(gt=0)

    quantity: int = Field(ge=0)


# Response DTO
class ProductResponse(BaseModel):

    id: int

    name: str

    description: str

    price: float

    quantity: int

    class Config:
        from_attributes = True