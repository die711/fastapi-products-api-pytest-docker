from app.models.product import Product

class TestProductModel:
    def test_create_product(self, db_session):
        product = Product(
            name = 'Test Product',
            description = "Test Description",
            price = 99.99,
            quantity = 10
        )
        print(f'antes id:', product.id)
        db_session.add(product)
        db_session.commit()
        db_session.refresh(product)
        print(f'despues id:',product.id)

        assert product.id is not None
        assert product.name == 'Test Product'
        assert product.description == "Test Description"
        assert product.price == 99.99
        assert product.quantity == 10

    def test_create_product_without_description(self, db_session):
        product = Product(
            name='Test Product',
            price=99.99,
            quantity=10
        )

        db_session.add(product)
        db_session.commit()
        db_session.refresh(product)

        assert product.id is not None
        assert product.description is None

    def test_update_product(self,db_session):
        product = Product(name='Original', price=100, quantity=10)
        db_session.add(product)
        db_session.commit()

        product.name = 'Updated'
        product.price = 150.00
        db_session.commit()
        db_session.refresh(product)

        assert product.name == 'Updated'
        assert product.price == 150.00

    def test_delete_product(self, db_session):
        product = Product(name='To Delete', price=100, quantity=5)
        db_session.add(product)
        db_session.commit()
        product_id = product.id

        db_session.delete(product)
        db_session.commit()

        deleted_product = db_session.query(Product).filter_by(id=product_id).first()
        assert deleted_product is None

    def test_product_quantity_update(self, db_session):
        product = Product(name="Test",price=100, quantity=10)
        db_session.add(product)
        db_session.commit()

        product.quantity = 5
        db_session.commit()
        db_session.refresh(product)

        assert product.quantity == 5

    def test_query_products_by_price(self, db_session):
        products =[
            Product(name='Cheap', price=50,quantity=5),
            Product(name='Medium', price=150,quantity=5),
            Product(name='Expensive', price=500,quantity=5),
        ]

        db_session.add_all(products)
        db_session.commit()

        result = db_session.query(Product).filter(
            Product.price >= 100,
            Product.price <= 200
        ).all()

        assert len(result) == 1
        assert result[0].name == 'Medium'

    def test_query_products_by_name(self, db_session):
        products = [
            Product(name='Laptop HP', price=800, quantity=5),
            Product(name='Laptop Dell', price=900, quantity=5),
            Product(name='Mouse', price=20, quantity=10),
        ]

        db_session.add_all(products)
        db_session.commit()

        result = db_session.query(Product).filter(
            Product.name.ilike('%Laptop%')
        ).all()

        assert len(result) == 2


