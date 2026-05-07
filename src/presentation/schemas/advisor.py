"""Pydantic schemas for Advisor profiles."""

import uuid
from typing import Literal, Optional
from urllib.parse import urlparse

from pydantic import BaseModel, field_validator

GOOGLE_BOOKING_HOSTS = {
    'calendar.app.google',
    'calendar.google.com',
}
MICROSOFT_BOOKING_HOSTS = {
    'outlook.office.com',
    'outlook.office365.com',
    'book.ms',
}


def _validate_booking_url(value: Optional[str], allowed_hosts: set[str]) -> Optional[str]:
    if value is None or value == '':
        return None
    parsed = urlparse(value)
    if parsed.scheme != 'https':
        raise ValueError('Booking URL must use https://')
    if parsed.hostname is None or parsed.hostname.lower() not in allowed_hosts:
        raise ValueError(
            f'Host not allowed; expected one of {sorted(allowed_hosts)}',
        )
    return value


class AdvisorProfileRead(BaseModel):
    """Schema for reading an advisor's profile."""

    advisor_id: uuid.UUID
    name: Optional[str] = None
    email: Optional[str] = None
    title: Optional[str] = None
    phone: Optional[str] = None
    faculty: Optional[str] = None
    office: Optional[str] = None
    bio: Optional[str] = None
    google_booking_url: Optional[str] = None
    microsoft_booking_url: Optional[str] = None
    preferred_booking_provider: Optional[Literal['google', 'microsoft']] = None

    class Config:
        from_attributes = True


class AdvisorProfileUpdate(BaseModel):
    """Schema for updating an advisor's profile."""

    name: Optional[str] = None
    title: Optional[str] = None
    phone: Optional[str] = None
    faculty: Optional[str] = None
    office: Optional[str] = None
    bio: Optional[str] = None
    google_booking_url: Optional[str] = None
    microsoft_booking_url: Optional[str] = None
    preferred_booking_provider: Optional[Literal['google', 'microsoft']] = None

    @field_validator('google_booking_url')
    @classmethod
    def _check_google_url(cls, v: Optional[str]) -> Optional[str]:
        return _validate_booking_url(v, GOOGLE_BOOKING_HOSTS)

    @field_validator('microsoft_booking_url')
    @classmethod
    def _check_microsoft_url(cls, v: Optional[str]) -> Optional[str]:
        return _validate_booking_url(v, MICROSOFT_BOOKING_HOSTS)
