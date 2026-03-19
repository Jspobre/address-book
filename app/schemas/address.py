from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class AddressBase(BaseModel):
    """Shared fields for create and update schemas."""

    label: str = Field(..., min_length=1, max_length=255, description="Name for the address e.g. 'Home', 'Office'")
    street: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    latitude: float = Field(..., ge=-90.0, le=90.0, description="Latitude between -90 and 90")
    longitude: float = Field(..., ge=-180.0, le=180.0, description="Longitude between -180 and 180")

    @field_validator("label", "street", "city", "country", mode="before")
    @classmethod
    def strip_whitespace(cls, value: str | None) -> str | None:
        """Remove leading and trailing whitespace from string fields."""
        if isinstance(value, str):
            stripped = value.strip()
            return stripped if stripped else None
        return value


class AddressCreate(AddressBase):
    """Schema for creating a new address."""
    pass


class AddressUpdate(BaseModel):
    """Schema for updating an address. All fields are optional."""

    label: str | None = Field(default=None, min_length=1, max_length=255)
    street: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=100)
    country: str | None = Field(default=None, max_length=100)
    latitude: float | None = Field(default=None, ge=-90.0, le=90.0)
    longitude: float | None = Field(default=None, ge=-180.0, le=180.0)


class AddressResponse(AddressBase):
    """Schema returned to the API caller"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)