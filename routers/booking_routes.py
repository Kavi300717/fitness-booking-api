from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models import User, Class, Booking
from schemas import BookingCreate, BookingResponse
from auth import get_current_user

router = APIRouter(prefix="/bookings", tags=["Bookings"])

@router.post("/book", response_model= BookingResponse)
def book_class(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    fitness_class = db.query(Class).filter(Class.id == booking.class_id).first()
    if not fitness_class:
        raise HTTPException(status_code=404, details="Class not found")

    if fitness_class.availableSlots <= 0:
        raise HTTPException(
            status_code = 400,
            details = "No available slots for this class"
        )
        
    existing_booking = db.query(Booking).filter(
        Booking.class_id == booking.class_id,
        Booking.user_id == current_user.id
    ).first()
    if existing_booking:
        raise HTTPException(
            status_code = 400,
            details = "You have already booked this class"
        )
        
    new_booking = Booking(
        class_id = booking.class_id,
        user_id = current_user.id,
        client_name = booking.client_name,
        client_email = booking.client_email
    )
    
    fitness_class.availableSlots -= 1
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking

@router.get("/bookings", response_model=List[BookingResponse])
def get_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    bookings = db.query(Booking).filter(Booking.user_id == current_user.id).all()
    return bookings