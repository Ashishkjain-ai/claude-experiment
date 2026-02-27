from backend.schemas import ProductCreate, ProductUpdate, ProductResponse
from pydantic import ValidationError
import pytest


class TestProductSchemas:
    def test_valid_product_create(self):
        p = ProductCreate(name="Widget", price=9.99, description="A widget", stock=5)
        assert p.name == "Widget"
        assert p.price == 9.99

    def test_empty_name_rejected(self):
        with pytest.raises(ValidationError):
            ProductCreate(name="", price=9.99, stock=5)

    def test_negative_price_rejected(self):
        with pytest.raises(ValidationError):
            ProductCreate(name="Widget", price=-1, stock=5)

    def test_zero_price_rejected(self):
        with pytest.raises(ValidationError):
            ProductCreate(name="Widget", price=0, stock=5)

    def test_negative_stock_rejected(self):
        with pytest.raises(ValidationError):
            ProductCreate(name="Widget", price=9.99, stock=-1)

    def test_zero_stock_allowed(self):
        p = ProductCreate(name="Widget", price=9.99, stock=0)
        assert p.stock == 0

    def test_partial_update(self):
        u = ProductUpdate(name="New Name")
        data = u.model_dump(exclude_unset=True)
        assert data == {"name": "New Name"}

    def test_product_response_from_attributes(self):
        p = ProductResponse(id=1, name="Widget", price=9.99, description="", stock=5)
        assert p.id == 1
