from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_country(db: Session):

    query = db.query(models.Country)

    country_all = query.all()
    country_all = (
        [new_data.to_dict() for new_data in country_all] if country_all else country_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"country_all": country_all},
    }
    return res


async def get_state_id(db: Session, id: int):

    query = db.query(models.State)
    query = query.filter(and_(models.State.id == id))

    state_one = query.first()

    state_one = (
        (state_one.to_dict() if hasattr(state_one, "to_dict") else vars(state_one))
        if state_one
        else state_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"state_one": state_one},
    }
    return res


async def post_country(db: Session, raw_data: schemas.PostCountry):
    country: str = raw_data.country

    record_to_be_added = {"country": country}
    new_country = models.Country(**record_to_be_added)
    db.add(new_country)
    db.commit()
    db.refresh(new_country)
    country_inserted_record = new_country.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"country_inserted_record": country_inserted_record},
    }
    return res


async def get_country_id(db: Session, id: int):

    query = db.query(models.Country)
    query = query.filter(and_(models.Country.id == id))

    country_one = query.first()

    country_one = (
        (
            country_one.to_dict()
            if hasattr(country_one, "to_dict")
            else vars(country_one)
        )
        if country_one
        else country_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"country_one": country_one},
    }
    return res


async def put_state_id(db: Session, raw_data: schemas.PutStateId):
    id: int = raw_data.id
    state: str = raw_data.state
    countryid: int = raw_data.countryid

    query = db.query(models.State)
    query = query.filter(and_(models.State.id == id))
    state_edited_record = query.first()

    if state_edited_record:
        for key, value in {"id": id, "state": state, "countryid": countryid}.items():
            setattr(state_edited_record, key, value)

        db.commit()

        db.refresh(state_edited_record)

        state_edited_record = (
            state_edited_record.to_dict()
            if hasattr(state_edited_record, "to_dict")
            else vars(state_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"state_edited_record": state_edited_record},
    }
    return res


async def get_state(db: Session):

    query = db.query(models.State)

    state_all = query.all()
    state_all = (
        [new_data.to_dict() for new_data in state_all] if state_all else state_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"state_all": state_all},
    }
    return res


async def post_state(db: Session, raw_data: schemas.PostState):
    state: str = raw_data.state
    countryid: int = raw_data.countryid

    record_to_be_added = {"state": state, "countryid": countryid}
    new_state = models.State(**record_to_be_added)
    db.add(new_state)
    db.commit()
    db.refresh(new_state)
    state_inserted_record = new_state.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"state_inserted_record": state_inserted_record},
    }
    return res


async def delete_state_id(db: Session, id: int):

    query = db.query(models.State)
    query = query.filter(and_(models.State.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        state_deleted = record_to_delete.to_dict()
    else:
        state_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"state_deleted": state_deleted},
    }
    return res


async def delete_country_id(db: Session, id: int):

    query = db.query(models.Country)
    query = query.filter(and_(models.Country.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        country_deleted = record_to_delete.to_dict()
    else:
        country_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"country_deleted": country_deleted},
    }
    return res


async def put_country_id(db: Session, raw_data: schemas.PutCountryId):
    id: int = raw_data.id
    country: str = raw_data.country

    query = db.query(models.Country)
    query = query.filter(and_(models.Country.id == id))
    country_edited_record = query.first()

    if country_edited_record:
        for key, value in {"id": id, "country": country}.items():
            setattr(country_edited_record, key, value)

        db.commit()

        db.refresh(country_edited_record)

        country_edited_record = (
            country_edited_record.to_dict()
            if hasattr(country_edited_record, "to_dict")
            else vars(country_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"country_edited_record": country_edited_record},
    }
    return res


async def get_getcountrybystate(db: Session, state: str, request: Request):
    header_id: str = request.headers.get("header-id")

    header_country: str = request.headers.get("header-country")

    header_state: str = request.headers.get("header-state")

    s = aliased(models.State)
    query = db.query(models.State, s)

    query = query.join(s, and_(models.State.id == country["id"]))

    success = query.first()

    if success:
        s1, s2 = success
        success = {
            "success_1": s1.to_dict() if hasattr(s1, "to_dict") else vars(s1),
            "success_2": s2.to_dict() if hasattr(s2, "to_dict") else vars(s2),
        }

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
