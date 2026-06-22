from sqlalchemy.orm import Session
from models.product_model import ProductDB


class ProductRepository:

    @staticmethod
    def get_all_products(db: Session):

        return db.query(ProductDB).all()

    @staticmethod
    def get_product_by_id(product_id: int,
                          db: Session):

        return db.query(ProductDB)\
                 .filter(ProductDB.id == product_id)\
                 .first()

    @staticmethod
    def create_product(product,
                       db: Session):

        db_product = ProductDB(**product.model_dump())

        db.add(db_product)

        db.commit()

        db.refresh(db_product)

        return db_product

    @staticmethod
    def delete_product(product,
                       db: Session):

        db.delete(product)

        db.commit()

    @staticmethod
    def update_product(db_product,
                       product,
                       db: Session):

        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity

        db.commit()

        db.refresh(db_product)

        return db_product