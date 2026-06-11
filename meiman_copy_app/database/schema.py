from pydantic import BaseModel
from .models import ChoiceMeimanHouse, RoleChoices
from datetime import datetime, date



class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    avatar: str
    phone_number: str
    password: str
    role: RoleChoices
    registered_date: date

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    avatar: str
    phone_number: str
    password: str


class MeimanHousesOutSchema(BaseModel):
    id: int
    meiman_image: str
    meiman_name: str
    description: str
    type_meiman: ChoiceMeimanHouse
    location: str
    price_day: int
    create_register: datetime

class MeimanHousesInputSchema(BaseModel):
    meiman_image: str
    meiman_name: str
    description: str
    type_meiman: ChoiceMeimanHouse
    location: str
    price_day: int


class MeimanHouseImageOutScheme(BaseModel):
    id: int
    meiman_house_images: str
    meiman_house_image_id: int


class MeimanHouseImageInputScheme(BaseModel):
    meiman_house_images: str
    meiman_house_image_id: int


class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str
    meiman_house_id: int



class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str
    meiman_house_id: int


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str
    meiman_service_id: int


class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str
    meiman_service_id: int

class RegionOutSchema(BaseModel):
    id: int
    region_name: str
    region_image: str
    meiman_region_id: int

class RegionInputSchema(BaseModel):
    region_name: str
    region_image: str
    meiman_region_id: int




class UserLoginSchema(BaseModel):
    first_name: str
    last_name: str
    password: str
