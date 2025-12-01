from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    username = Column(String, primary_key=False )
    height_cm = Column(Float, primary_key=False )
    weight_kg = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Subscriptions(Base):
    __tablename__ = 'subscriptions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    plan_name = Column(String, primary_key=False )
    price_cents = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    start_date = Column(DateTime, primary_key=False )
    end_date = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    total_amount_cents = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    shipping_address_json = Column(String, primary_key=False )
    items_json = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Instructors(Base):
    __tablename__ = 'instructors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    bio = Column(String, primary_key=False )
    image_url = Column(String, primary_key=False )
    instagram_handle = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Disciplines(Base):
    __tablename__ = 'disciplines'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class FitnessClasses(Base):
    __tablename__ = 'fitness_classes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    instructor_id = Column(Integer, primary_key=False )
    discipline_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    duration_seconds = Column(Integer, primary_key=False )
    difficulty_rating = Column(Float, primary_key=False )
    is_live = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class WorkoutSessions(Base):
    __tablename__ = 'workout_sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    class_id = Column(Integer, primary_key=False )
    total_output_kj = Column(Integer, primary_key=False )
    avg_cadence = Column(Integer, primary_key=False )
    calories_burned = Column(Integer, primary_key=False )
    is_pr = Column(Integer, primary_key=False )
    completed_at = Column(DateTime, primary_key=False )


class MetricLogs(Base):
    __tablename__ = 'metric_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_id = Column(Integer, primary_key=False )
    timestamp_offset = Column(Integer, primary_key=False )
    output = Column(Integer, primary_key=False )
    cadence = Column(Integer, primary_key=False )
    resistance = Column(Integer, primary_key=False )
    heart_rate = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


