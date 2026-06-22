from fastapi import HTTPException

from repositories.product_repository import ProductRepository


class ProductService:

    @staticmethod
    def get_all_products(db):

        return ProductRepository.get_all_products(db)

    @staticmethod
    def get_product_by_id(product_id,
                          db):

        product = ProductRepository.get_product_by_id(
            product_id,
            db
        )

        if not product:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return product

    @staticmethod
    def create_product(product,
                       db):

        existing_product = ProductRepository.get_product_by_id(
            product.id,
            db
        )

        if existing_product:
            raise HTTPException(
                status_code=400,
                detail="Product ID already exists"
            )

        return ProductRepository.create_product(
            product,
            db
        )

    @staticmethod
    def update_product(product_id,
                       product,
                       db):

        db_product = ProductRepository.get_product_by_id(
            product_id,
            db
        )

        if not db_product:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return ProductRepository.update_product(
            db_product,
            product,
            db
        )

    @staticmethod
    def delete_product(product_id,
                       db):

        db_product = ProductRepository.get_product_by_id(
            product_id,
            db
        )

        if not db_product:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        ProductRepository.delete_product(
            db_product,
            db
        )

        return {
            "message": "Product deleted successfully"
        }