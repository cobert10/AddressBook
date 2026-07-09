from app.schemas.address import AddressCreate, AddressUpdate, AddressResponse
from pydantic import ValidationError
import pytest

def test_address_create_valid():
    """Test creating a valid address"""
    address = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=40.7128,
        longitude=-74.0060
    )
    assert address.street == "12345 trinidad St"
    assert address.latitude == 40.7128

def test_address_create_invalid_latitude():
    """Test that invalid latitude raises error"""
    with pytest.raises(ValidationError):
        AddressCreate(
            street="12345 trinidad St",
            city="Sampaloc",
            country="Philippines",
            latitude=100,  
            longitude=-74.0060
        )

def test_address_update_partial():
    """Test partial update with only city"""
    update = AddressUpdate(city="Taguig")
    data = update.model_dump(exclude_unset=True)
    assert data == {"city": "Taguig"}
    assert "street" not in data

def test_address_create_missing_required():
    """Test that missing required field raises error"""
    with pytest.raises(ValidationError):
        AddressCreate(
            street="1235 Binondo St",
            # Missing city, country, latitude, longitude
        )
