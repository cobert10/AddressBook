import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.database import Base
from app.services import address_service
from app.schemas.address import AddressCreate, AddressUpdate

@pytest.fixture
def db_session():
    """Create test database session"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

def test_create_address_service(db_session):
    """Test creating address through service layer"""
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=14.6042,
        longitude=120.9822
    )

    result = address_service.create_address(db_session, address_data)

    assert result.id is not None
    assert result.street == "12345 trinidad St"
    assert result.city == "Sampaloc"

def test_get_address_not_found(db_session):
    """Test getting non-existent address"""
    result = address_service.get_address_by_id(db_session, 999)
    assert result is None

def test_get_addresses_nearby_service(db_session):
    """Test nearby search through service layer"""
    # Create test address
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=14.6042,
        longitude=120.9822
    )
    address_service.create_address(db_session, address_data)

    # Search nearby
    results = address_service.get_addresses_nearby(
        db_session, 14.6042, 120.9822, distance_km=5
    )

    assert len(results) == 1
    assert results[0].city == "Sampaloc"
    assert hasattr(results[0], 'distance_km')
    assert results[0].distance_km < 1  # Very close
