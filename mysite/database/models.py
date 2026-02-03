from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, DateTime, ForeignKey, SmallInteger, Text, Date
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import datetime, date


class Role_Choices(str, PyEnum):
    owner = 'owner'
    client = 'client'



class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(32))
    country_image: Mapped[str] = mapped_column(String)

    user_country: Mapped[List["UserProfile"]] = relationship(back_populates='country',
                                                             cascade='all, delete-orphan')
    city_country: Mapped[List["City"]] = relationship(back_populates='countries',
                                                             cascade='all, delete-orphan')
    hotel_country: Mapped[List["Hotel"]] = relationship(back_populates='countri',
                                                             cascade='all, delete-orphan')


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    email: Mapped[str] = mapped_column(String(32), unique=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    user_image: Mapped[Optional[int]] = mapped_column(String, nullable=True)
    phone_number: Mapped[Optional[int]] = mapped_column(String, nullable=True)
    role: Mapped[Role_Choices] = mapped_column(Enum(Role_Choices), nullable=False, default=Role_Choices.client)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(Country, back_populates='user_country')

    hotel_owner: Mapped[List["Hotel"]] = relationship(back_populates='owner',
                                                             cascade='all, delete-orphan')
    bookings: Mapped[List["Booking"]] = relationship(back_populates='user',
                                                     cascade='all, delete-orphan')
    reviews: Mapped[List["Review"]] = relationship(back_populates='user',
                                                   cascade='all, delete-orphan')
    tokens: Mapped[List["RefreshToken"]] = relationship(back_populates='user_token',
                                                   cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(32))
    city_image: Mapped[str] = mapped_column(String)
    countries_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    countries: Mapped[Country] = relationship(Country, back_populates='city_country')

    hotel_city: Mapped[List["Hotel"]] = relationship(back_populates='city',
                                                             cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.city_name}'


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(32))
    service_image: Mapped[str] = mapped_column(String)

    hotel_service: Mapped[List["Hotel"]] = relationship(back_populates='service',
                                                              cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.service_name}'


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(64))
    hotel_stars: Mapped[int] = mapped_column(SmallInteger)
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship(City, back_populates='hotel_city')
    countri_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    countri: Mapped[Country] = relationship(Country, back_populates='hotel_country')
    street: Mapped[str] = mapped_column(String(100))
    postal_index: Mapped[int] = mapped_column(Integer)
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))
    service: Mapped[Service] = relationship(Service, back_populates='hotel_service')
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    owner: Mapped[UserProfile] = relationship(UserProfile, back_populates='hotel_owner')

    hotel_images: Mapped[List["HotelImage"]] = relationship(back_populates='hotel',
                                                              cascade='all, delete-orphan')
    rooms: Mapped[List["Room"]] = relationship(back_populates='hotel',
                                               cascade='all, delete-orphan')
    bookings: Mapped[List["Booking"]] = relationship(back_populates='hotel',
                                                     cascade='all, delete-orphan')
    reviews: Mapped[List["Review"]] = relationship(back_populates='hotel',
                                                   cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.hotel_name}'



class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[str] = mapped_column(String)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_images')



class RoomStatusChoices(str, PyEnum):
    free = 'свободен'
    booked = 'забронирован'
    busy = 'занят'


class RoomTypeChoices(str, PyEnum):
    lux = 'люкс'
    semi_lux = 'полулюкс'
    economy = 'эконом'
    family = 'семейный'
    single = 'одноместный'


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped["Hotel"] = relationship(Hotel, back_populates='rooms')
    room_number: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomTypeChoices] = mapped_column(Enum(RoomTypeChoices), nullable=False)
    room_status: Mapped[RoomStatusChoices] = mapped_column(Enum(RoomStatusChoices), nullable=False)
    price: Mapped[int] = mapped_column(Integer)
    room_description: Mapped[str] = mapped_column(Text)
    images: Mapped[List["RoomImage"]] = relationship(back_populates='room',
                                                     cascade='all, delete-orphan')
    bookings: Mapped[List["Booking"]] = relationship(back_populates='room',
                                                     cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.room_number}'


class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_image: Mapped[str] = mapped_column(String)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped["Room"] = relationship(Room, back_populates='images')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped["Hotel"] = relationship(Hotel, back_populates='bookings')
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped["Room"] = relationship(Room, back_populates='bookings')
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped["UserProfile"] = relationship(UserProfile, back_populates='bookings')
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped["Hotel"] = relationship(Hotel, back_populates='reviews')
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped["UserProfile"] = relationship(UserProfile, back_populates='reviews')
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    stars: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user_token: Mapped[UserProfile] = relationship(UserProfile, back_populates='tokens')
    token: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
