from fastapi import FastAPI
import uvicorn
from mysite.admin.setup import setup_admin
from mysite.api import (user, city, country, hotel_image, hotel,
                        review, room_image, room, auth, booking, service)


booking_app = FastAPI(title='Booking_Site')
setup_admin(booking_app)
booking_app.include_router(auth.auth_router)
booking_app.include_router(user.user_router)
booking_app.include_router(city.city_router)
booking_app.include_router(country.country_router)
booking_app.include_router(hotel.hotel_router)
booking_app.include_router(hotel_image.hotel_image_router)
booking_app.include_router(review.review_router)
booking_app.include_router(room.room_router)
booking_app.include_router(room_image.room_image_router)
booking_app.include_router(booking.booking_router)
booking_app.include_router(service.service_router)


if __name__ == '__main__':
    uvicorn.run(booking_app, host='127.0.0.1', port=8000)