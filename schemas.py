from pydantic import BaseModel, EmailStr
from  datetime import datetime
from typing import Optional

class UserSignup(BaseModel):
    name: str
    email: EmailStr
    password: str
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
class Token(BaseModel):
    access_token: str
    token_type: str
    
class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int
    
class ClassResponse(BaseModel):
    id: int
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int
    
    class Config:
        from_attributes = True
        
class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr
    
class BookingResponse(BaseModel):
    id: int
    class_id: int
    client_name: str
    client_email: str
    booked_at: datetime
    fitness_class: ClassResponse
    
    class Config:
        from_attributes =True