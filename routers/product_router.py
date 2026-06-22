from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db

from schemas.product_schema import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)

from services.product_service import ProductService

router = APIRouter()


# Get All Products
@router.get(
    "/products",
    response_model=list[ProductResponse]
)
def get_all_products(
    db: Session = Depends(get_db)
):

    return ProductService.get_all_products(db)


# Get Product By Id
@router.get(
    "/products/{product_id}",
    response_model=ProductResponse
)
def get_product_by_id(
    product_id: int,
    db: Session = Depends(get_db)
):

    return ProductService.get_product_by_id(
        product_id,
        db
    )


# Create Product
@router.post(
    "/products",
    response_model=ProductResponse
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    return ProductService.create_product(
        product,
        db
    )


# Update Product
@router.put(
    "/products/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):

    return ProductService.update_product(
        product_id,
        product,
        db
    )


# Delete Product
@router.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return ProductService.delete_product(
        product_id,
        db
    )