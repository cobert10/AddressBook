import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.database import Base
from app.db.models import Address
from app.repositories import address_repository
from app.schemas.address import AddressCreate, AddressUpdate


@pytest.fixture
def db_session():
    """Create a test database session"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()


def test_create_address(db_session):
    """Test creating an address"""
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=40.7128,
        longitude=-74.0060
    )
    
    result = address_repository.create(db_session, address_data)
    
    assert result.id is not None
    assert result.street == "12345 trinidad St"
    assert result.created_at is not None


def test_get_by_id(db_session):
    """Test retrieving address by ID"""
    # Create test address
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=40.7128,
        longitude=-74.0060
    )
    created = address_repository.create(db_session, address_data)
    
    # Retrieve it
    result = address_repository.get_by_id(db_session, created.id)
    
    assert result is not None
    assert result.id == created.id
    assert result.street == "12345 trinidad St"


def test_update_address(db_session):
    """Test updating an address"""
    # Create test address
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=40.7128,
        longitude=-74.0060
    )
    created = address_repository.create(db_session, address_data)
    
    # Update city
    update_data = AddressUpdate(city="Taguig")
    result = address_repository.update(db_session, created.id, update_data)
    
    assert result is not None
    assert result.city == "Taguig"
    assert result.street == "12345 trinidad St"  # Other fields unchanged


def test_delete_address(db_session):
    """Test deleting an address"""
    # Create test address
    address_data = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=40.7128,
        longitude=-74.0060
    )
    created = address_repository.create(db_session, address_data)
    
    # Delete it
    result = address_repository.delete(db_session, created.id)
    assert result is True
    
    # Verify it's gone
    deleted = address_repository.get_by_id(db_session, created.id)
    assert deleted is None


def test_get_all_with_pagination(db_session):
    """Test getting all addresses with pagination"""
    # Create multiple addresses
    for i in range(5):
        address_data = AddressCreate(
            street=f"12345 trinidad St #{i}",
            city="Sampaloc",
            country="Philippines",
            latitude=40.7128 + i * 0.01,
            longitude=-74.0060
        )
        address_repository.create(db_session, address_data)
    
    # Get first 3
    results = address_repository.get_all(db_session, skip=0, limit=3)
    assert len(results) == 3
    
    # Get next 2
    results = address_repository.get_all(db_session, skip=3, limit=3)
    assert len(results) == 2


def test_get_within_distance(db_session):
    """Test finding addresses within distance"""
    # Create addresses at different locations
    sampaloc = AddressCreate(
        street="12345 trinidad St",
        city="Sampaloc",
        country="Philippines",
        latitude=14.6042,
        longitude=120.9822
    )
    taguig = AddressCreate(
        street="1235 Binondo St",
        city="Taguig",
        country="Philippines",
        latitude=14.5176,
        longitude=121.0509
    )
    
    address_repository.create(db_session, sampaloc)
    address_repository.create(db_session, taguig)
    
    # Search near Sampaloc (5km radius)
    results = address_repository.get_within_distance(
        db_session, 14.6042, 120.9822, distance_km=5
    )
    
    assert len(results) == 1  # Should only find Sampaloc address
    assert results[0][0].city == "Sampaloc"
    assert results[0][1] < 5  # Distance should be less than 5km


def test_get_within_distance_multiple_results(db_session):
    """Test finding multiple addresses within distance"""
    # Create addresses close together
    addresses = [
        AddressCreate(
            street=f"Address {i}",
            city="Sampaloc",
            country="Philippines",
            latitude=14.6042 + i * 0.001,
            longitude=120.9822
        )
        for i in range(3)
    ]
    
    for addr in addresses:
        address_repository.create(db_session, addr)
    
    # Search with larger radius
    results = address_repository.get_within_distance(
        db_session, 14.6042, 120.9822, distance_km=10
    )
    
    assert len(results) == 3
    # Results should be sorted by distance
    assert results[0][1] <= results[1][1] <= results[2][1]
