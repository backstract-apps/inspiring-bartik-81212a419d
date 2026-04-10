from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    phone: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: Optional[str]=None
    otp: Optional[str]=None
    validity: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMaysonPlatformAuth(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    is_verified: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    lot_name: Optional[str]=None
    location: Optional[str]=None


class ReadParkingLots(BaseModel):
    lot_name: Optional[str]=None
    location: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    slot_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    is_available: Optional[bool]=None


class ReadParkingSlots(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    slot_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    is_available: Optional[bool]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None


class ReadVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[datetime.time]=None
    exit_time: Optional[datetime.time]=None


class ReadParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[datetime.time]=None
    exit_time: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    phone: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
