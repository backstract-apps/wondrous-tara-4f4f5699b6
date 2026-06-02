from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    spot_id: Optional[Union[int, float]]=None
    entry_time_dt: Any
    exit_time_dt: Any
    total_amount: float
    payment_status: Optional[str]=None
    qr_code: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    spot_id: Optional[Union[int, float]]=None
    entry_time_dt: Any
    exit_time_dt: Any
    total_amount: float
    payment_status: Optional[str]=None
    qr_code: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: str
    address: str
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    total_spots: int
    available_spots: Optional[Union[int, float]]=None
    hourly_rate: float
    daily_rate: Optional[float]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: str
    address: str
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    total_spots: int
    available_spots: Optional[Union[int, float]]=None
    hourly_rate: float
    daily_rate: Optional[float]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: str
    spot_type: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: str
    spot_type: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserVehicles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    license_plate: str
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserVehicles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    license_plate: str
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingSpots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    spot_number: str = Field(..., max_length=10)
    spot_type: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Optional[Union[int, float]]=None
    spot_number: str = Field(..., max_length=10)
    spot_type: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserVehicles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    license_plate: str = Field(..., max_length=20)
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    spot_id: Optional[Union[int, float]]=None
    entry_time_dt: str = Field(..., max_length=100)
    exit_time_dt: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    payment_status: Optional[str]=None
    qr_code: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    total_spots: Union[int, float] = Field(...)
    available_spots: Optional[Union[int, float]]=None
    hourly_rate: Any = Field(...)
    daily_rate: Optional[Any]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserVehiclesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    license_plate: str = Field(..., max_length=20)
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    operator_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    total_spots: Union[int, float] = Field(...)
    available_spots: Optional[Union[int, float]]=None
    hourly_rate: Any = Field(...)
    daily_rate: Optional[Any]=None
    operating_hours: Optional[str]=None
    amenities: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    spot_id: Optional[Union[int, float]]=None
    entry_time_dt: str = Field(..., max_length=100)
    exit_time_dt: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    payment_status: Optional[str]=None
    qr_code: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
