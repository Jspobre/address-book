from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.logging import get_logger
from app.db.session import get_db
from app.schemas.address import AddressCreate, AddressResponse, AddressUpdate
from app.services import address_service

logger = get_logger(__name__)

router = APIRouter(prefix="/addresses", tags=["Addresses"])


@router.post("/", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
def create_address(payload: AddressCreate, db: Session = Depends(get_db)):
    """Create a new address."""
    logger.info("POST /addresses")
    return address_service.create_address(db, payload)


@router.get("/", response_model=list[AddressResponse])
def list_addresses(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    """Return a list of all addresses."""
    logger.info("GET /addresses")
    return address_service.list_addresses(db, skip=skip, limit=limit)


@router.get("/nearby", response_model=list[AddressResponse])
def get_nearby_addresses(
    latitude: float = Query(..., ge=-90.0, le=90.0),
    longitude: float = Query(..., ge=-180.0, le=180.0),
    distance_km: float = Query(..., gt=0, le=20000),
    db: Session = Depends(get_db),
):
    """Return all addresses within a given distance from a location."""
    logger.info("GET /addresses/nearby")
    return address_service.get_nearby_addresses(db, latitude, longitude, distance_km)


@router.get("/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    """Get a single address by ID"""
    logger.info("GET /addresses/%d", address_id)
    address = address_service.get_address(db, address_id)
    if address is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")
    return address


@router.patch("/{address_id}", response_model=AddressResponse)
def update_address(address_id: int, payload: AddressUpdate, db: Session = Depends(get_db)):
    """Update an existing address."""
    logger.info("PATCH /addresses/%d", address_id)
    address = address_service.update_address(db, address_id, payload)
    if address is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")
    return address


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    """Delete an address by a given ID """
    logger.info("DELETE /addresses/%d", address_id)
    deleted = address_service.delete_address(db, address_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")