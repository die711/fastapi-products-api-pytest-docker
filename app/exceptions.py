class ProductException(Exception):
    pass


class ProductNotFoundError(ProductException):
    def __init__(self, product_id: int):
        self.product_id = product_id
        super().__init__(f'Product with id {product_id} not found')

class ProductDuplicatedError(ProductException):
    def __init__(self, product_name: str):
        self.product_id = product_name
        super().__init__(f'Product with name {product_name} is already exists')

class InsufficientStockError(ProductException):
        def __init__(self, product_id: int, requested: int, available: int):
            self.product_id = product_id
            self.requested = requested
            self.available = available
            super().__init__(
                f'Insufficient stock for product {product_id}',
                f'Requested: {requested}, Available: {available}'
            )