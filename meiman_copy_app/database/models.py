from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Text, Date, DateTime, Enum, ForeignKey
from enum import Enum as PyEnum
from typing import List, Optional
from datetime import date, datetime



class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class ChoiceMeimanHouse(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    recreation_area = 'recreation_area'
    hostel = 'hostel'
    hotel = 'hotel'
    yurt = 'yurt'


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(40))
    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    phone_number: Mapped[str] = mapped_column(String)
    password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[RoleChoices] = mapped_column(String, Enum(RoleChoices), default=RoleChoices.client)
    registered_date: Mapped[date] = mapped_column(Date, default=date.today)

    users_token: Mapped[List['Token']] = relationship(back_populates='user_token', cascade='all, delete-orphan')




class Token(Base):
    __tablename__ = 'token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user_token: Mapped[UserProfile] = relationship(back_populates='users_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)




class MeimanHouses(Base):
    __tablename__ = 'meiman_house'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    meiman_image: Mapped[str] = mapped_column(String)
    meiman_name: Mapped[str] = mapped_column(String(50))
    description: Mapped[str] = mapped_column(Text)
    type_meiman: Mapped[ChoiceMeimanHouse] = mapped_column(Enum(ChoiceMeimanHouse), default=ChoiceMeimanHouse.apartment)
    location: Mapped[str] = mapped_column(String(150))
    price_day: Mapped[int] = mapped_column(Integer)
    create_register: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)



    meiman_category: Mapped[List['Category']] = relationship(back_populates='meiman_house_category', cascade='all, delete-orphan')
    meiman_service: Mapped[List['Service']] = relationship(back_populates='meiman_service', cascade='all, delete-orphan')
    meiman_region: Mapped[List['Region']] = relationship(back_populates='meiman_region', cascade='all, delete-orphan')
    meiman_house_image: Mapped[List['MeimanHouseImage']] = relationship(back_populates='meiman_house_image', cascade='all, delete-orphan')




class MeimanHouseImage(Base):
    __tablename__ = 'meiman_house_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    meiman_house_images: Mapped[str] = mapped_column(String)
    meiman_house_image_id: Mapped[int] = mapped_column(ForeignKey('meiman_house.id'))

    meiman_house_image: Mapped[MeimanHouses] = relationship(back_populates='meiman_house_image')









class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_image: Mapped[str] = mapped_column(String)
    category_name: Mapped[str] = mapped_column(String)
    meiman_house_id: Mapped[int] = mapped_column(ForeignKey('meiman_house.id'))


    meiman_house_category: Mapped[MeimanHouses] = relationship(back_populates='meiman_category')





class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(Text)
    service_image: Mapped[str] = mapped_column(String)
    meiman_service_id: Mapped[int] = mapped_column(ForeignKey('meiman_house.id'))

    meiman_service: Mapped[MeimanHouses] = relationship(back_populates='meiman_service')





class Region(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name: Mapped[str] = mapped_column(String(30))
    region_image: Mapped[str] = mapped_column(String)
    meiman_region_id: Mapped[int]= mapped_column(ForeignKey('meiman_house.id'))

    meiman_region: Mapped[MeimanHouses] = relationship(back_populates='meiman_region')

