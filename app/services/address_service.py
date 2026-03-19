from geopy.distance import geodesic
from sqlalchemy.orm import Session

from app.core.logging import get_logger
from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate

logger = get_logger(__name__)


def create_address(db: Session, payload: AddressCreate) -> Address:
    """Create and save a new address."""
    logger.info("Creating address: label=%r", payload.label)
    address = Address(**payload.model_dump())
    db.add(address)
    db.commit()
    db.refresh(address)
    logger.info("Address created: id=%d", address.id)
    return address


def get_address(db: Session, address_id: int) -> Address | None:
    """Fetch a single address by ID."""
    logger.debug("Fetching address: id=%d", address_id)
    return db.get(Address, address_id)


def list_addresses(db: Session, skip: int = 0, limit: int = 100) -> list[Address]:
    """Fetch a paginated list of all addresses."""
    logger.debug("Listing addresses: skip=%d limit=%d", skip, limit)
    return db.query(Address).offset(skip).limit(limit).all()


def update_address(db: Session, address_id: int, payload: AddressUpdate) -> Address | None:
    """Update an existing address. Returns None if not found."""
    address = get_address(db, address_id)
    if address is None:
        logger.warning("Update failed, address not found: id=%d", address_id)
        return None

    changes = payload.model_dump(exclude_unset=True)
    for field, value in changes.items():
        setattr(address, field, value)

    db.commit()
    db.refresh(address)
    logger.info("Address updated: id=%d", address_id)
    return address


def delete_address(db: Session, address_id: int) -> bool:
    """Delete an address. Returns True if deleted, False if not found."""
    address = get_address(db, address_id)
    if address is None:
        logger.warning("Delete failed, address not found: id=%d", address_id)
        return False

    db.delete(address)
    db.commit()
    logger.info("Address deleted: id=%d", address_id)
    return True


def get_nearby_addresses(
    db: Session,
    center_lat: float,
    center_lon: float,
    distance_km: float,
) -> list[Address]:
    """Return all addresses within a given distance from a location."""
    logger.info("Nearby search: centre=(%s, %s) radius=%skm", center_lat, center_lon, distance_km)

    all_addresses = db.query(Address).all()
    center = (center_lat, center_lon)

    nearby = []
    for addr in all_addresses:
        point = (addr.latitude, addr.longitude)
        dist = geodesic(center, point).kilometers
        if dist <= distance_km:
            nearby.append(addr)

    logger.info("Nearby search found %d result(s)", len(nearby))
    return nearby