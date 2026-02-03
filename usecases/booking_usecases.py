from repos.booking_repo import create_booking, get_booking, update_booking
from events.booking_events import emit_event
from datetime import datetime

def create_booking_usecase(booking_data):
    booking = create_booking(booking_data)
    emit_event("booking.created", {
        "id": booking.id,
        "user_id": booking.user_id,
        "provider_id": booking.provider_id,
        "service_type": booking.service_type,
        "scheduled_time": str(booking.scheduled_time),
        "status": booking.status,
        "created_at": str(booking.created_at),
        "updated_at": str(booking.updated_at)
    })
    return booking

def get_booking_usecase(booking_id):
    return get_booking(booking_id)

def update_booking_usecase(booking_id, update_data):
    booking = update_booking(booking_id, update_data)
    if booking:
        emit_event("booking.updated", {
            "id": booking.id,
            "status": booking.status
        })
    return booking

def cancel_booking_usecase(booking_id):
    booking = update_booking(booking_id, {"status": "canceled"})
    if booking:
        emit_event("booking.canceled", {
            "id": booking.id,
            "status": booking.status
        })
    return booking
