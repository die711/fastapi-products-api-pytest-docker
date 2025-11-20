import pytest
from pydantic import ValidationError
from app.schemas import ProductCreate, ProductUpdate, ProductResponse


class TestProductSchemas:

    def test_product_create_valid(self):
        data = {
            'name': 'Laptop',
            'description': 'Gaming laptop',
            'price': 1299.99,
            'quantity': 5
        }

        schema = ProductCreate(**data)

        assert schema.name == 'Laptop'
        assert schema.description == 'Gaming laptop'
        assert schema.price == 1299.99
        assert schema.quantity == 5

    def test_product_create_without_description(self):
        data = {
            'name' : 'Mouse',
            'price': 25.99,
            'quantity': 50
        }

        schema = ProductCreate(**data)
        assert schema.name == 'Mouse'
        assert schema.description is None
        assert schema.price == 25.99

    def test_product_create_missing_required_fields(self):
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(name='Laptop')

        errors = exc_info.value.errors()
        assert len(errors) >= 2
        field_names = [error['loc'][0] for error in errors]
        print('field_names')
        print(field_names)
        assert 'price' in field_names
        assert 'quantity' in field_names


    def test_product_create_invalid_types(self):
        with pytest.raises(ValidationError):
            ProductCreate(
                name='Product',
                price='not a number',
                quantity=5
            )

    def test_product_update_partial(self):
        schema = ProductUpdate(price=999.99)
        assert schema.price == 999.99
        assert schema.name is None
        assert schema.quantity is None
        assert schema.description is None

        schema = ProductUpdate(name='New Name')
        assert schema.name == 'New Name'
        assert schema.price is None

    def test_product_update_multiple_fields(self):
        data = {
            'name' : 'Updated Product',
            'price': 199.99,
            'quantity': 25
        }

        schema = ProductUpdate(**data)
        assert schema.price == 199.99
        assert schema.quantity == 25

    def test_product_response_serialization(self):
        data = {
            'id': 1,
            'name': 'Product',
            'description': 'Description',
            'price': 99.99,
            'quantity': 10
        }

        schema = ProductResponse(**data)

        assert schema.id == 1
        assert schema.name == 'Product'
        assert schema.price == 99.99
        assert schema.quantity == 10

    def test_product_response_dict(self):
        schema = ProductResponse(
            id = 1,
            name = 'Test',
            description = 'Desc',
            price = 50.0,
            quantity = 5
        )

        data = schema.model_dump()
        assert isinstance(data, dict)
        assert data['id'] == 1
        assert data['name'] == 'Test'




        