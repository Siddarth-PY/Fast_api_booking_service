from fastapi import APIRouter, HTTPException
from domain.models import Booking
from usecases.booking_usecases import create_booking_usecase, get_booking_usecase, update_booking_usecase, cancel_booking_usecase

router = APIRouter(prefix="/api/v1/bookings")

# Use Pydantic model for request
@router.post("/", response_model=Booking)
def create_booking(booking: Booking):
    return create_booking_usecase(booking.dict())

@router.get("/{booking_id}", response_model=Booking)
def get_booking(booking_id: int):
    booking = get_booking_usecase(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.put("/{booking_id}", response_model=Booking)
def update_booking(booking_id: int, update_data: dict):
    booking = update_booking_usecase(booking_id, update_data)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.put("/{booking_id}/cancel", response_model=Booking)
def cancel_booking(booking_id: int):
    booking = cancel_booking_usecase(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking
