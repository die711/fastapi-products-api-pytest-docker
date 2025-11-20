from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas import ProductResponse, ProductUpdate, ProductCreate
from app.services import ProductService
from app.exceptions import ProductNotFoundError, InsufficientStockError, ProductDuplicatedError

router = APIRouter(prefix='/products', tags=['products'])

@router.get('/', response_model=List[ProductResponse])
def get_all_products(
    skip: int = Query(0, ge=0, description='Numero de productos a saltar'),
    limit: int = Query(100, ge=1, le=1000, description='Limite de products a retornar'),
    db: Session = Depends(get_db)
):
    return ProductService.get_all_products(db, skip, limit)

@router.get('/{product_id}', response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    try:
        return ProductService.get_product_by_id(db, product_id)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = str(e)
        )

@router.get('/search/', response_model=List[ProductResponse])
def search_products(
        name: str = Query(..., min_length=1, description='Nomber del producto a buscar'),
        db: Session = Depends(get_db)
):
    return ProductService.search_products_by_name(db, name)

@router.get('/price-range/', response_model=List[ProductResponse])
def get_products_by_price_range(
        min_price: float = Query(..., ge=0, description='Precio minimo'),
        max_price: float = Query(..., ge=0, description='Precio maximo'),
        db: Session = Depends(get_db)
):
    return ProductService.get_products_by_price_range(db, min_price, max_price)

@router.post('/', response_model=ProductResponse, status_code = status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    try:
        return ProductService.create_product(db, product)
    except ProductDuplicatedError as e:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )

@router.put('/{product_id}', response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    try:
        return ProductService.update_product(db, product_id, product)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = str(e)
        )

@router.delete('/{product_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    try:
        ProductService.delete_product(db,product_id)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= str(e)
        )


@router.get('/{product_id}/check-stock/')
def check_product_stock(
        product_id: int,
        quantity: int = Query(..., ge=1, description='Cantidad requerida'),
        db: Session = Depends(get_db)
):
    try:
        available = ProductService.check_stock_availability(db, product_id, quantity)
        return {
            'product_id': product_id,
            'quantity_requested': quantity,
            'available': available
        }
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = str(e)
        )


@router.post('/{product_id}/reduce-stock', response_model=ProductResponse)
def reduce_product_stock(
        product_id: int,
        quantity: int = Query(..., ge=1, description='Cantidad a reducir el stock'),
        db: Session = Depends(get_db)
):
    try:
        return ProductService.reduce_stock(db, product_id, quantity)
    except ProductNotFoundError as e:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = str(e)
        )

    except InsufficientStockError as e:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = {
                'message': str(e),
                'product_id': e.product_id,
                'requested_quantity': e.requested,
                'available': e.available
            }
        )

















