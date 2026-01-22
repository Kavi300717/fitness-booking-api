from fastapi import FastAPI
from database import engine, Base
from routers import auth_routes, class_routes, booking_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = "Fitness Studio Booking API",
    descrription="API for booking fitness classes",
    version="1.0.0"
)

app.include_router(auth_routes.router)
app.include_router(class_routes.router)
app.include_router(booking_routes.router)

@app.get("/")
def root():
    return {"message": "Welcome to Fitness Studio Booking API",
            "docs": "/docs",
            "endpoints": {
                "signup": "POST /signup",
                "login": "POST /login",
                "create_class": "POST /classes",
                "get_classes": "GET /classes",
                "book_class": "POST /book",
                "get_bookings": "GET /bookings"
            }}