from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    keycloak_id = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, nullable=True)
    role = Column(String, default="mechanic", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class RaceSession(Base):
    __tablename__ = "race_sessions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    track = Column(String, nullable=False)
    status = Column(String, default="active", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    telemetry = relationship("TelemetryData", back_populates="session", cascade="all, delete-orphan")


class TelemetryData(Base):
    __tablename__ = "telemetry_data"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("race_sessions.id"), nullable=False, index=True)
    car_number = Column(Integer, nullable=False)
    speed = Column(Float, nullable=False)
    rpm = Column(Integer, nullable=False)
    gear = Column(Integer, nullable=False)
    engine_temp = Column(Float, nullable=False)
    tire_wear = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    session = relationship("RaceSession", back_populates="telemetry")