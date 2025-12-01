from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    height_cm: Optional[float]=None
    weight_kg: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    height_cm: Optional[float]=None
    weight_kg: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    price_cents: Optional[int]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    price_cents: Optional[int]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    total_amount_cents: Optional[int]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    items_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount_cents: Optional[int]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    items_json: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Instructors(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    bio: Optional[str]=None
    image_url: Optional[str]=None
    instagram_handle: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadInstructors(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    bio: Optional[str]=None
    image_url: Optional[str]=None
    instagram_handle: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Disciplines(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadDisciplines(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FitnessClasses(BaseModel):
    instructor_id: Optional[int]=None
    discipline_id: Optional[int]=None
    title: Optional[str]=None
    duration_seconds: Optional[int]=None
    difficulty_rating: Optional[float]=None
    is_live: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFitnessClasses(BaseModel):
    instructor_id: Optional[int]=None
    discipline_id: Optional[int]=None
    title: Optional[str]=None
    duration_seconds: Optional[int]=None
    difficulty_rating: Optional[float]=None
    is_live: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WorkoutSessions(BaseModel):
    user_id: Optional[int]=None
    class_id: Optional[int]=None
    total_output_kj: Optional[int]=None
    avg_cadence: Optional[int]=None
    calories_burned: Optional[int]=None
    is_pr: Optional[int]=None
    completed_at: Optional[Any]=None


class ReadWorkoutSessions(BaseModel):
    user_id: Optional[int]=None
    class_id: Optional[int]=None
    total_output_kj: Optional[int]=None
    avg_cadence: Optional[int]=None
    calories_burned: Optional[int]=None
    is_pr: Optional[int]=None
    completed_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MetricLogs(BaseModel):
    session_id: Optional[int]=None
    timestamp_offset: Optional[int]=None
    output: Optional[int]=None
    cadence: Optional[int]=None
    resistance: Optional[int]=None
    heart_rate: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMetricLogs(BaseModel):
    session_id: Optional[int]=None
    timestamp_offset: Optional[int]=None
    output: Optional[int]=None
    cadence: Optional[int]=None
    resistance: Optional[int]=None
    heart_rate: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFitnessClasses(BaseModel):
    instructor_id: Optional[int]=None
    discipline_id: Optional[int]=None
    title: Optional[str]=None
    duration_seconds: Optional[int]=None
    difficulty_rating: Optional[Any]=None
    is_live: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFitnessClassesId(BaseModel):
    id: Optional[int]=None
    instructor_id: Optional[int]=None
    discipline_id: Optional[int]=None
    title: Optional[str]=None
    duration_seconds: Optional[int]=None
    difficulty_rating: Optional[Any]=None
    is_live: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMetricLogs(BaseModel):
    session_id: Optional[int]=None
    timestamp_offset: Optional[int]=None
    output: Optional[int]=None
    cadence: Optional[int]=None
    resistance: Optional[int]=None
    heart_rate: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMetricLogsId(BaseModel):
    id: Optional[int]=None
    session_id: Optional[int]=None
    timestamp_offset: Optional[int]=None
    output: Optional[int]=None
    cadence: Optional[int]=None
    resistance: Optional[int]=None
    heart_rate: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    total_amount_cents: Optional[int]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    items_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount_cents: Optional[int]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    items_json: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDisciplinesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDisciplines(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    price_cents: Optional[int]=None
    status: Optional[str]=None
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    price_cents: Optional[int]=None
    status: Optional[str]=None
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInstructors(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    bio: Optional[str]=None
    image_url: Optional[str]=None
    instagram_handle: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInstructorsId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    bio: Optional[str]=None
    image_url: Optional[str]=None
    instagram_handle: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkoutSessions(BaseModel):
    user_id: Optional[int]=None
    class_id: Optional[int]=None
    total_output_kj: Optional[int]=None
    avg_cadence: Optional[int]=None
    calories_burned: Optional[int]=None
    is_pr: Optional[int]=None
    completed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkoutSessionsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    class_id: Optional[int]=None
    total_output_kj: Optional[int]=None
    avg_cadence: Optional[int]=None
    calories_burned: Optional[int]=None
    is_pr: Optional[int]=None
    completed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    height_cm: Optional[Any]=None
    weight_kg: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    height_cm: Optional[Any]=None
    weight_kg: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFitnessClassesIdQueryParams(BaseModel):
    """Query parameter validation for get_fitness_classes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMetricLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_metric_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMetricLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_metric_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWorkoutSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_workout_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDisciplinesIdQueryParams(BaseModel):
    """Query parameter validation for get_disciplines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDisciplinesIdQueryParams(BaseModel):
    """Query parameter validation for delete_disciplines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFitnessClassesIdQueryParams(BaseModel):
    """Query parameter validation for delete_fitness_classes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInstructorsIdQueryParams(BaseModel):
    """Query parameter validation for get_instructors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInstructorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_instructors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkoutSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_workout_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
