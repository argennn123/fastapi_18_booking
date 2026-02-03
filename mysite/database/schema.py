from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, date
from .models import Role_Choices


class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str

class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    username: str
    password: str
    age: Optional[int]
    user_image: Optional[str]
    phone_number: Optional[str]
    role: Role_Choices
    country_id: Optional[int]


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    username: str
    password: str
    age: Optional[int]
    user_image: Optional[str]
    phone_number: Optional[str]
    role: Role_Choices
    country_id: Optional[int]
    created_date: datetime


class CityInputSchema(BaseModel):
    city_name: str
    city_image: Optional[str]
    countries_id: int

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: Optional[str]
    countries_id: int

class ServiceInputSchema(BaseModel):
    id: int
    service_name: str
    service_image: Optional[str]

class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: Optional[str]


class HotelInputSchema(BaseModel):
    hotel_name: str
    hotel_stars: int
    city_id: int
    countri_id: int
    street: str
    postal_index: int
    description: str
    owner_id: int


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    hotel_stars: int
    city_id: int
    countri_id: int
    street: str
    postal_index: int
    description: str
    owner_id: int


class HotelImageInputSchema(BaseModel):
    hotel_image: str
    hotel_id: int

class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image: str
    hotel_id: int

class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    room_type: str
    room_status: str
    price: int
    room_description: str

class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    room_type: str
    room_status: str
    price: int
    room_description: str


class RoomImageInputSchema(BaseModel):
    room_image: str
    room_id: int

class RoomImageOutSchema(BaseModel):
    id: int
    room_image: str
    room_id: int


class BookingInputSchema(BaseModel):
    hotel_id: int
    room_id: int
    user_id: int
    check_in: date
    check_out: date

class BookingOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_id: int
    user_id: int
    check_in: date
    check_out: date
    created_date: datetime

class ReviewInputSchema(BaseModel):
    hotel_id: int
    user_id: int
    comment: Optional[str]
    stars: Optional[int]

class ReviewOutSchema(BaseModel):
    id: int
    hotel_id: int
    user_id: int
    comment: Optional[str]
    stars: Optional[int]
    created_date: datetime
