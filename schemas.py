from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Country(BaseModel):
    country: Optional[str]=None


class ReadCountry(BaseModel):
    country: Optional[str]=None
    class Config:
        from_attributes = True


class State(BaseModel):
    state: Optional[str]=None
    countryid: Optional[int]=None


class ReadState(BaseModel):
    state: Optional[str]=None
    countryid: Optional[int]=None
    class Config:
        from_attributes = True




class PostCountry(BaseModel):
    country: Optional[str]=None

    class Config:
        from_attributes = True



class PutStateId(BaseModel):
    id: int = Field(...)
    state: Optional[str]=None
    countryid: Optional[int]=None

    class Config:
        from_attributes = True



class PostState(BaseModel):
    state: Optional[str]=None
    countryid: Optional[int]=None

    class Config:
        from_attributes = True



class PutCountryId(BaseModel):
    id: int = Field(...)
    country: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStateIdQueryParams(BaseModel):
    """Query parameter validation for get_state_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCountryIdQueryParams(BaseModel):
    """Query parameter validation for get_country_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStateIdQueryParams(BaseModel):
    """Query parameter validation for delete_state_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCountryIdQueryParams(BaseModel):
    """Query parameter validation for delete_country_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGetcountrybystateQueryParams(BaseModel):
    """Query parameter validation for get_getcountrybystate"""
    state: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
