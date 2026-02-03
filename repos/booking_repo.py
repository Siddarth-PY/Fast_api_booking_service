from database import SessionLocal, BookingDB
from datetime import datetime

def create_booking(booking_data):
    db = SessionLocal()
    booking = BookingDB(**booking_data)
    db.add(booking)
    db.commit()
    db.refresh(booking)
    db.close()
    return booking

def get_booking(booking_id):
    db = SessionLocal()
    booking = db.query(BookingDB).filter(BookingDB.id == booking_id).first()
    db.close()
    return booking

def update_booking(booking_id, update_data):
    db = SessionLocal()
    booking = db.query(BookingDB).filter(BookingDB.id == booking_id).first()
    if booking:
        for key, value in update_data.items():
            setattr(booking, key, value)
        booking.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(booking)
    db.close()
    return booking
