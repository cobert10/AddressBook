from sqlalchemy.orm import Session
from app.db.models import Address
from app.schemas.address import AddressCreate, AddressUpdate
from typing import List, Optional
from geopy.distance import geodesic
from typing import List, Tuple


def create(db: Session, address: AddressCreate) -> Address:
    """Create a new address in the database"""
    db_address = Address(
        street=address.street,
        city=address.city,
        state=address.state,
        postal_code=address.postal_code,
        country=address.country,
        latitude=address.latitude,
        longitude=address.longitude
    )
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address

def get_by_id(db: Session, address_id: int) -> Optional[Address]:
    """Get a single address by ID"""
    return db.query(Address).filter(Address.id == address_id).first()

def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[Address]:
    """Get all addresses with pagination"""
    return db.query(Address).offset(skip).limit(limit).all()

def update(db: Session, address_id: int, address_update: AddressUpdate) -> Optional[Address]:
    """Update an existing address"""
    db_address = get_by_id(db, address_id)

    if not db_address:
        return None

    # Only update fields that were provided
    update_data = address_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_address, field, value)

    db.commit()
    db.refresh(db_address)
    return db_address

def delete(db: Session, address_id: int) -> bool:
    """Delete an address by ID"""
    db_address = get_by_id(db, address_id)

    if not db_address:
        return False

    db.delete(db_address)
    db.commit()
    return True


def get_within_distance(
    db: Session,
    latitude: float,
    longitude: float,
    distance_km: float
) -> List[Tuple[Address, float]]:
    """Find addresses within radius and return with distances"""
    search_point = (latitude, longitude)
    results = []

    # Get all addresses
    all_addresses = db.query(Address).all()

    for address in all_addresses:
        address_point = (address.latitude, address.longitude)
        distance = geodesic(search_point, address_point).kilometers

        if distance <= distance_km:
            results.append((address, distance))

    # Sort by distance
    results.sort(key=lambda x: x[1])

    return results

