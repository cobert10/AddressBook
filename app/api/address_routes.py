from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.schemas.address import (
    AddressCreate,
    AddressUpdate,
    AddressResponse,
    AddressWithDistance,
)
from app.services import address_service
from app.core.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter(
    prefix="/addresses",
    tags=["addresses"]
)

@router.post(
    "",
    response_model=AddressResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new address",
    description="Create a new address with coordinates"
)
def create_address(
    address: AddressCreate,
    db: Session = Depends(get_db)
):
    """Create a new address with coordinates"""
    logger.info(f"API request: Create address in {address.city}")

    try:
        result = address_service.create_address(db, address)
        return result
    except Exception as e:
        logger.error(f"Error in create_address endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error creating address"
        )

@router.get(
    "/{address_id}",
    response_model=AddressResponse,
    summary="Get address by ID",
    description="Retrieve a single address by its ID"
)
def get_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    """Retrieve a single address by ID"""
    logger.info(f"API request: Get address {address_id}")

    result = address_service.get_address_by_id(db, address_id)

    if not result:
        logger.warning(f"Address {address_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Address with ID {address_id} not found"
        )

    return result

@router.get(
    "",
    response_model=List[AddressResponse],
    summary="List all addresses",
    description="Get all addresses with pagination"
)
def list_addresses(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """List all addresses with pagination"""
    logger.info(f"API request: List addresses (skip={skip}, limit={limit})")

    try:
        results = address_service.get_all_addresses(db, skip, limit)
        return results
    except Exception as e:
        logger.error(f"Error in list_addresses endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving addresses"
        )

@router.put(
    "/{address_id}",
    response_model=AddressResponse,
    summary="Update an address",
    description="Update an existing address by ID"
)
def update_address(
    address_id: int,
    address_update: AddressUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing address by ID"""
    logger.info(f"API request: Update address {address_id}")

    try:
        result = address_service.update_address(db, address_id, address_update)

        if not result:
            logger.warning(f"Address {address_id} not found for update")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with ID {address_id} not found"
            )

        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in update_address endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error updating address"
        )

@router.delete(
    "/{address_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an address",
    description="Delete an address by ID"
)
def delete_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    """Delete an address by ID"""
    logger.info(f"API request: Delete address {address_id}")

    try:
        result = address_service.delete_address(db, address_id)

        if not result:
            logger.warning(f"Address {address_id} not found for deletion")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Address with ID {address_id} not found"
            )

        return None  # 204 returns no content
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in delete_address endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error deleting address"
        )

@router.get(
    "/nearby",
    response_model=List[AddressWithDistance],
    summary="Find nearby addresses",
    description="Find addresses within a specified distance from coordinates"
)
def get_nearby_addresses(
    latitude: float = Query(..., ge=-90, le=90, description="Search center latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Search center longitude"),
    distance_km: float = Query(..., gt=0, description="Search radius in kilometers"),
    db: Session = Depends(get_db)
):
    """Find addresses within a specified distance from coordinates"""
    logger.info(
        f"API request: Search addresses near ({latitude}, {longitude}) "
        f"within {distance_km}km"
    )

    try:
        results = address_service.get_addresses_nearby(
            db, latitude, longitude, distance_km
        )
        return results
    except Exception as e:
        logger.error(f"Error in get_nearby_addresses endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error searching nearby addresses"
        )
