# app/services/address_service.py

from sqlalchemy.orm import Session
from app.repositories import address_repository
from app.schemas.address import (
    AddressCreate,
    AddressUpdate,
    AddressResponse,
    AddressWithDistance
)
from typing import List, Optional
from app.core.logging_config import get_logger

logger = get_logger(__name__)

def create_address(db: Session, address: AddressCreate) -> AddressResponse:
    """Create a new address in the database"""
    logger.info(f"Creating address in {address.city}, {address.country}")

    try:
        db_address = address_repository.create(db, address)
        logger.info(f"Successfully created address with ID: {db_address.id}")
        return AddressResponse.model_validate(db_address)
    except Exception as e:
        logger.error(f"Error creating address: {str(e)}")
        raise

def get_address_by_id(db: Session, address_id: int) -> Optional[AddressResponse]:
    """Get an address by its ID"""
    logger.info(f"Fetching address with ID: {address_id}")

    db_address = address_repository.get_by_id(db, address_id)

    if not db_address:
        logger.warning(f"Address with ID {address_id} not found")
        return None

    logger.info(f"Successfully retrieved address ID: {address_id}")
    return AddressResponse.model_validate(db_address)

def get_all_addresses(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> List[AddressResponse]:
    """Get all addresses with pagination"""
    logger.info(f"Fetching addresses (skip={skip}, limit={limit})")

    try:
        addresses = address_repository.get_all(db, skip, limit)
        logger.info(f"Successfully retrieved {len(addresses)} addresses")
        return [AddressResponse.model_validate(addr) for addr in addresses]
    except Exception as e:
        logger.error(f"Error fetching addresses: {str(e)}")
        raise

def update_address(
    db: Session,
    address_id: int,
    address_update: AddressUpdate
) -> Optional[AddressResponse]:
    """Update an existing address"""
    logger.info(f"Updating address ID: {address_id}")

    try:
        db_address = address_repository.update(db, address_id, address_update)

        if not db_address:
            logger.warning(f"Address with ID {address_id} not found for update")
            return None

        logger.info(f"Successfully updated address ID: {address_id}")
        return AddressResponse.model_validate(db_address)
    except Exception as e:
        logger.error(f"Error updating address {address_id}: {str(e)}")
        raise

def delete_address(db: Session, address_id: int) -> bool:
    """Delete an address by ID"""
    logger.info(f"Deleting address ID: {address_id}")

    try:
        result = address_repository.delete(db, address_id)

        if result:
            logger.info(f"Successfully deleted address ID: {address_id}")
        else:
            logger.warning(f"Address with ID {address_id} not found for deletion")

        return result
    except Exception as e:
        logger.error(f"Error deleting address {address_id}: {str(e)}")
        raise

def get_addresses_nearby(
    db: Session,
    latitude: float,
    longitude: float,
    distance_km: float
) -> List[AddressWithDistance]:
    """Find addresses within a specified radius from coordinates"""
    logger.info(
        f"Searching for addresses near ({latitude}, {longitude}) "
        f"within {distance_km}km radius"
    )

    try:
        results = address_repository.get_within_distance(
            db, latitude, longitude, distance_km
        )

        # Transform results to include distance
        addresses_with_distance = []
        for address, distance in results:
            address_dict = AddressResponse.model_validate(address).model_dump()
            address_dict['distance_km'] = round(distance, 2)
            addresses_with_distance.append(AddressWithDistance(**address_dict))

        logger.info(f"Found {len(addresses_with_distance)} addresses within radius")
        return addresses_with_distance
    except Exception as e:
        logger.error(f"Error searching nearby addresses: {str(e)}")
        raise
