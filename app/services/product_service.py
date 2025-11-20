from typing import List
from sqlalchemy.orm import Session
from app.exceptions import ProductNotFoundError, InsufficientStockError, ProductDuplicatedError

from app.models import Product
from app.schemas import ProductCreate, ProductUpdate


class ProductService:

    @staticmethod
    def get_all_products(db: Session, skip: int = 0, limit: int = 100) -> List[Product]:
        return db.query(Product).offset(skip).limit(limit).all()

    @staticmethod
    def get_product_by_id(db: Session, product_id: int) -> Product:
        product = db.query(Product).filter(Product.id == product_id).first()

        if not product:
            raise ProductNotFoundError(product_id)

        return product

    @staticmethod
    def create_product(db: Session, product_data: ProductCreate) -> Product:
        db_product = db.query(Product).filter(Product.name == product_data.name).first()

        if db_product:
            raise ProductDuplicatedError(product_data.name)

        db_product = Product(**product_data.model_dump())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)

        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> None:
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            raise ProductNotFoundError(product_id)

        db.delete(db_product)
        db.commit()

    @staticmethod
    def search_products_by_name(db: Session, name: str) -> List[Product]:
        return db.query(Product).filter(Product.name.ilike(f'%{name}%')).all()


    @staticmethod
    def update_product(db: Session, product_id: int, product_data: ProductUpdate):
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            raise ProductNotFoundError(product_id)

        update_data = product_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_product, key, value)

        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def get_products_by_price_range(db: Session, min_price: float, max_price: float) -> List[Product]:
        return db.query(Product).filter(
            Product.price >= min_price,
            Product.price <= max_price
        ).all()

    @staticmethod
    def check_stock_availability(db: Session, product_id: int, quantity: int) -> bool:
        product = db.query(Product).filter(Product.id == product_id).first()

        if not product:
            raise ProductNotFoundError(product_id)

        return product.quantity >= quantity

    @staticmethod
    def reduce_stock(db: Session,product_id: int, quantity: int) -> Product:
        product = db.query(Product).filter(Product.id == product_id).first()

        if not product:
            raise ProductNotFoundError(product_id)

        if product.quantity < quantity:
            raise InsufficientStockError(product_id, quantity, product.quantity)

        product.quantity -=quantity
        db.commit()
        db.refresh(product)
        return product











