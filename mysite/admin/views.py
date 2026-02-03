from mysite.database.models import UserProfile, Country, City, Service, Hotel, HotelImage, Room, RoomImage, Review, Booking
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class CountryAdmin(ModelView, model=Country):
    column_list = [Country.country_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.city_name, City.countries_id]


class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.service_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.hotel_name, Hotel.hotel_stars]


class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.hotel_id]


class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_number, Room.room_type]


class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.room_id]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.user_id, Review.hotel_id]


class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.hotel_id,Booking.user_id,Booking.room_id,]

