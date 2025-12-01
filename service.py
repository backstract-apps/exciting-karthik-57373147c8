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
        return None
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


async def get_metric_logs(db: Session):

    query = db.query(models.MetricLogs)

    metric_logs_all = query.all()
    metric_logs_all = (
        [new_data.to_dict() for new_data in metric_logs_all]
        if metric_logs_all
        else metric_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_logs_all": metric_logs_all},
    }
    return res


async def get_subscriptions(db: Session):

    query = db.query(models.Subscriptions)

    subscriptions_all = query.all()
    subscriptions_all = (
        [new_data.to_dict() for new_data in subscriptions_all]
        if subscriptions_all
        else subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_all": subscriptions_all},
    }
    return res


async def get_subscriptions_id(db: Session, id: int):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    subscriptions_one = query.first()

    subscriptions_one = (
        (
            subscriptions_one.to_dict()
            if hasattr(subscriptions_one, "to_dict")
            else vars(subscriptions_one)
        )
        if subscriptions_one
        else subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_one": subscriptions_one},
    }
    return res


async def get_fitness_classes_id(db: Session, id: int):

    query = db.query(models.FitnessClasses)
    query = query.filter(and_(models.FitnessClasses.id == id))

    fitness_classes_one = query.first()

    fitness_classes_one = (
        (
            fitness_classes_one.to_dict()
            if hasattr(fitness_classes_one, "to_dict")
            else vars(fitness_classes_one)
        )
        if fitness_classes_one
        else fitness_classes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fitness_classes_one": fitness_classes_one},
    }
    return res


async def post_fitness_classes(db: Session, raw_data: schemas.PostFitnessClasses):
    instructor_id: int = raw_data.instructor_id
    discipline_id: int = raw_data.discipline_id
    title: str = raw_data.title
    duration_seconds: int = raw_data.duration_seconds
    difficulty_rating: float = raw_data.difficulty_rating
    is_live: int = raw_data.is_live
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "is_live": is_live,
        "created_at": created_at,
        "discipline_id": discipline_id,
        "instructor_id": instructor_id,
        "duration_seconds": duration_seconds,
        "difficulty_rating": difficulty_rating,
    }
    new_fitness_classes = models.FitnessClasses(**record_to_be_added)
    db.add(new_fitness_classes)
    db.commit()
    db.refresh(new_fitness_classes)
    fitness_classes_inserted_record = new_fitness_classes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fitness_classes_inserted_record": fitness_classes_inserted_record},
    }
    return res


async def put_fitness_classes_id(db: Session, raw_data: schemas.PutFitnessClassesId):
    id: int = raw_data.id
    instructor_id: int = raw_data.instructor_id
    discipline_id: int = raw_data.discipline_id
    title: str = raw_data.title
    duration_seconds: int = raw_data.duration_seconds
    difficulty_rating: float = raw_data.difficulty_rating
    is_live: int = raw_data.is_live
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.FitnessClasses)
    query = query.filter(and_(models.FitnessClasses.id == id))
    fitness_classes_edited_record = query.first()

    if fitness_classes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "is_live": is_live,
            "created_at": created_at,
            "discipline_id": discipline_id,
            "instructor_id": instructor_id,
            "duration_seconds": duration_seconds,
            "difficulty_rating": difficulty_rating,
        }.items():
            setattr(fitness_classes_edited_record, key, value)

        db.commit()
        db.refresh(fitness_classes_edited_record)

        fitness_classes_edited_record = (
            fitness_classes_edited_record.to_dict()
            if hasattr(fitness_classes_edited_record, "to_dict")
            else vars(fitness_classes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fitness_classes_edited_record": fitness_classes_edited_record},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def get_metric_logs_id(db: Session, id: int):

    query = db.query(models.MetricLogs)
    query = query.filter(and_(models.MetricLogs.id == id))

    metric_logs_one = query.first()

    metric_logs_one = (
        (
            metric_logs_one.to_dict()
            if hasattr(metric_logs_one, "to_dict")
            else vars(metric_logs_one)
        )
        if metric_logs_one
        else metric_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_logs_one": metric_logs_one},
    }
    return res


async def post_metric_logs(db: Session, raw_data: schemas.PostMetricLogs):
    session_id: int = raw_data.session_id
    timestamp_offset: int = raw_data.timestamp_offset
    output: int = raw_data.output
    cadence: int = raw_data.cadence
    resistance: int = raw_data.resistance
    heart_rate: int = raw_data.heart_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "output": output,
        "cadence": cadence,
        "created_at": created_at,
        "heart_rate": heart_rate,
        "resistance": resistance,
        "session_id": session_id,
        "timestamp_offset": timestamp_offset,
    }
    new_metric_logs = models.MetricLogs(**record_to_be_added)
    db.add(new_metric_logs)
    db.commit()
    db.refresh(new_metric_logs)
    metric_logs_inserted_record = new_metric_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_logs_inserted_record": metric_logs_inserted_record},
    }
    return res


async def put_metric_logs_id(db: Session, raw_data: schemas.PutMetricLogsId):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    timestamp_offset: int = raw_data.timestamp_offset
    output: int = raw_data.output
    cadence: int = raw_data.cadence
    resistance: int = raw_data.resistance
    heart_rate: int = raw_data.heart_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MetricLogs)
    query = query.filter(and_(models.MetricLogs.id == id))
    metric_logs_edited_record = query.first()

    if metric_logs_edited_record:
        for key, value in {
            "id": id,
            "output": output,
            "cadence": cadence,
            "created_at": created_at,
            "heart_rate": heart_rate,
            "resistance": resistance,
            "session_id": session_id,
            "timestamp_offset": timestamp_offset,
        }.items():
            setattr(metric_logs_edited_record, key, value)

        db.commit()
        db.refresh(metric_logs_edited_record)

        metric_logs_edited_record = (
            metric_logs_edited_record.to_dict()
            if hasattr(metric_logs_edited_record, "to_dict")
            else vars(metric_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_logs_edited_record": metric_logs_edited_record},
    }
    return res


async def delete_metric_logs_id(db: Session, id: int):

    query = db.query(models.MetricLogs)
    query = query.filter(and_(models.MetricLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        metric_logs_deleted = record_to_delete.to_dict()
    else:
        metric_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"metric_logs_deleted": metric_logs_deleted},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_workout_sessions_id(db: Session, id: int):

    query = db.query(models.WorkoutSessions)
    query = query.filter(and_(models.WorkoutSessions.id == id))

    workout_sessions_one = query.first()

    workout_sessions_one = (
        (
            workout_sessions_one.to_dict()
            if hasattr(workout_sessions_one, "to_dict")
            else vars(workout_sessions_one)
        )
        if workout_sessions_one
        else workout_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workout_sessions_one": workout_sessions_one},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    total_amount_cents: int = raw_data.total_amount_cents
    status: str = raw_data.status
    shipping_address_json: str = raw_data.shipping_address_json
    items_json: str = raw_data.items_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "items_json": items_json,
            "updated_at": updated_at,
            "total_amount_cents": total_amount_cents,
            "shipping_address_json": shipping_address_json,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()
        db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_instructors(db: Session):

    query = db.query(models.Instructors)

    instructors_all = query.all()
    instructors_all = (
        [new_data.to_dict() for new_data in instructors_all]
        if instructors_all
        else instructors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_all": instructors_all},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    user_id: int = raw_data.user_id
    total_amount_cents: int = raw_data.total_amount_cents
    status: str = raw_data.status
    shipping_address_json: str = raw_data.shipping_address_json
    items_json: str = raw_data.items_json
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "items_json": items_json,
        "updated_at": updated_at,
        "total_amount_cents": total_amount_cents,
        "shipping_address_json": shipping_address_json,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def get_fitness_classes(db: Session):

    query = db.query(models.FitnessClasses)

    fitness_classes_all = query.all()
    fitness_classes_all = (
        [new_data.to_dict() for new_data in fitness_classes_all]
        if fitness_classes_all
        else fitness_classes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fitness_classes_all": fitness_classes_all},
    }
    return res


async def get_disciplines_id(db: Session, id: int):

    query = db.query(models.Disciplines)
    query = query.filter(and_(models.Disciplines.id == id))

    disciplines_one = query.first()

    disciplines_one = (
        (
            disciplines_one.to_dict()
            if hasattr(disciplines_one, "to_dict")
            else vars(disciplines_one)
        )
        if disciplines_one
        else disciplines_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"disciplines_one": disciplines_one},
    }
    return res


async def put_disciplines_id(db: Session, raw_data: schemas.PutDisciplinesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Disciplines)
    query = query.filter(and_(models.Disciplines.id == id))
    disciplines_edited_record = query.first()

    if disciplines_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(disciplines_edited_record, key, value)

        db.commit()
        db.refresh(disciplines_edited_record)

        disciplines_edited_record = (
            disciplines_edited_record.to_dict()
            if hasattr(disciplines_edited_record, "to_dict")
            else vars(disciplines_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"disciplines_edited_record": disciplines_edited_record},
    }
    return res


async def delete_disciplines_id(db: Session, id: int):

    query = db.query(models.Disciplines)
    query = query.filter(and_(models.Disciplines.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        disciplines_deleted = record_to_delete.to_dict()
    else:
        disciplines_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"disciplines_deleted": disciplines_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_disciplines(db: Session, raw_data: schemas.PostDisciplines):
    name: str = raw_data.name
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
    }
    new_disciplines = models.Disciplines(**record_to_be_added)
    db.add(new_disciplines)
    db.commit()
    db.refresh(new_disciplines)
    disciplines_inserted_record = new_disciplines.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"disciplines_inserted_record": disciplines_inserted_record},
    }
    return res


async def delete_fitness_classes_id(db: Session, id: int):

    query = db.query(models.FitnessClasses)
    query = query.filter(and_(models.FitnessClasses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fitness_classes_deleted = record_to_delete.to_dict()
    else:
        fitness_classes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fitness_classes_deleted": fitness_classes_deleted},
    }
    return res


async def post_subscriptions(db: Session, raw_data: schemas.PostSubscriptions):
    user_id: int = raw_data.user_id
    plan_name: str = raw_data.plan_name
    price_cents: int = raw_data.price_cents
    status: str = raw_data.status
    start_date: str = convert_to_datetime(raw_data.start_date)
    end_date: str = convert_to_datetime(raw_data.end_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "end_date": end_date,
        "plan_name": plan_name,
        "created_at": created_at,
        "start_date": start_date,
        "price_cents": price_cents,
    }
    new_subscriptions = models.Subscriptions(**record_to_be_added)
    db.add(new_subscriptions)
    db.commit()
    db.refresh(new_subscriptions)
    subscriptions_inserted_record = new_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_inserted_record": subscriptions_inserted_record},
    }
    return res


async def put_subscriptions_id(db: Session, raw_data: schemas.PutSubscriptionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    plan_name: str = raw_data.plan_name
    price_cents: int = raw_data.price_cents
    status: str = raw_data.status
    start_date: str = convert_to_datetime(raw_data.start_date)
    end_date: str = convert_to_datetime(raw_data.end_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))
    subscriptions_edited_record = query.first()

    if subscriptions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "end_date": end_date,
            "plan_name": plan_name,
            "created_at": created_at,
            "start_date": start_date,
            "price_cents": price_cents,
        }.items():
            setattr(subscriptions_edited_record, key, value)

        db.commit()
        db.refresh(subscriptions_edited_record)

        subscriptions_edited_record = (
            subscriptions_edited_record.to_dict()
            if hasattr(subscriptions_edited_record, "to_dict")
            else vars(subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_edited_record": subscriptions_edited_record},
    }
    return res


async def delete_subscriptions_id(db: Session, id: int):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscriptions_deleted = record_to_delete.to_dict()
    else:
        subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_deleted": subscriptions_deleted},
    }
    return res


async def get_instructors_id(db: Session, id: int):

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))

    instructors_one = query.first()

    instructors_one = (
        (
            instructors_one.to_dict()
            if hasattr(instructors_one, "to_dict")
            else vars(instructors_one)
        )
        if instructors_one
        else instructors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_one": instructors_one},
    }
    return res


async def post_instructors(db: Session, raw_data: schemas.PostInstructors):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    bio: str = raw_data.bio
    image_url: str = raw_data.image_url
    instagram_handle: str = raw_data.instagram_handle
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "bio": bio,
        "image_url": image_url,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "instagram_handle": instagram_handle,
    }
    new_instructors = models.Instructors(**record_to_be_added)
    db.add(new_instructors)
    db.commit()
    db.refresh(new_instructors)
    instructors_inserted_record = new_instructors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_inserted_record": instructors_inserted_record},
    }
    return res


async def put_instructors_id(db: Session, raw_data: schemas.PutInstructorsId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    bio: str = raw_data.bio
    image_url: str = raw_data.image_url
    instagram_handle: str = raw_data.instagram_handle
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))
    instructors_edited_record = query.first()

    if instructors_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "image_url": image_url,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "instagram_handle": instagram_handle,
        }.items():
            setattr(instructors_edited_record, key, value)

        db.commit()
        db.refresh(instructors_edited_record)

        instructors_edited_record = (
            instructors_edited_record.to_dict()
            if hasattr(instructors_edited_record, "to_dict")
            else vars(instructors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_edited_record": instructors_edited_record},
    }
    return res


async def delete_instructors_id(db: Session, id: int):

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        instructors_deleted = record_to_delete.to_dict()
    else:
        instructors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_deleted": instructors_deleted},
    }
    return res


async def get_disciplines(db: Session):

    query = db.query(models.Disciplines)

    disciplines_all = query.all()
    disciplines_all = (
        [new_data.to_dict() for new_data in disciplines_all]
        if disciplines_all
        else disciplines_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"disciplines_all": disciplines_all},
    }
    return res


async def post_workout_sessions(db: Session, raw_data: schemas.PostWorkoutSessions):
    user_id: int = raw_data.user_id
    class_id: int = raw_data.class_id
    total_output_kj: int = raw_data.total_output_kj
    avg_cadence: int = raw_data.avg_cadence
    calories_burned: int = raw_data.calories_burned
    is_pr: int = raw_data.is_pr
    completed_at: str = convert_to_datetime(raw_data.completed_at)

    record_to_be_added = {
        "is_pr": is_pr,
        "user_id": user_id,
        "class_id": class_id,
        "avg_cadence": avg_cadence,
        "completed_at": completed_at,
        "calories_burned": calories_burned,
        "total_output_kj": total_output_kj,
    }
    new_workout_sessions = models.WorkoutSessions(**record_to_be_added)
    db.add(new_workout_sessions)
    db.commit()
    db.refresh(new_workout_sessions)
    workout_sessions_inserted_record = new_workout_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workout_sessions_inserted_record": workout_sessions_inserted_record},
    }
    return res


async def put_workout_sessions_id(db: Session, raw_data: schemas.PutWorkoutSessionsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    class_id: int = raw_data.class_id
    total_output_kj: int = raw_data.total_output_kj
    avg_cadence: int = raw_data.avg_cadence
    calories_burned: int = raw_data.calories_burned
    is_pr: int = raw_data.is_pr
    completed_at: str = convert_to_datetime(raw_data.completed_at)

    query = db.query(models.WorkoutSessions)
    query = query.filter(and_(models.WorkoutSessions.id == id))
    workout_sessions_edited_record = query.first()

    if workout_sessions_edited_record:
        for key, value in {
            "id": id,
            "is_pr": is_pr,
            "user_id": user_id,
            "class_id": class_id,
            "avg_cadence": avg_cadence,
            "completed_at": completed_at,
            "calories_burned": calories_burned,
            "total_output_kj": total_output_kj,
        }.items():
            setattr(workout_sessions_edited_record, key, value)

        db.commit()
        db.refresh(workout_sessions_edited_record)

        workout_sessions_edited_record = (
            workout_sessions_edited_record.to_dict()
            if hasattr(workout_sessions_edited_record, "to_dict")
            else vars(workout_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workout_sessions_edited_record": workout_sessions_edited_record},
    }
    return res


async def delete_workout_sessions_id(db: Session, id: int):

    query = db.query(models.WorkoutSessions)
    query = query.filter(and_(models.WorkoutSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workout_sessions_deleted = record_to_delete.to_dict()
    else:
        workout_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workout_sessions_deleted": workout_sessions_deleted},
    }
    return res


async def get_workout_sessions(db: Session):

    query = db.query(models.WorkoutSessions)

    workout_sessions_all = query.all()
    workout_sessions_all = (
        [new_data.to_dict() for new_data in workout_sessions_all]
        if workout_sessions_all
        else workout_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workout_sessions_all": workout_sessions_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    height_cm: float = raw_data.height_cm
    weight_kg: float = raw_data.weight_kg
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "username": username,
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    height_cm: float = raw_data.height_cm
    weight_kg: float = raw_data.weight_kg
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
