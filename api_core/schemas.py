from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    keycloak_id: str
    username: str
    email: Optional[str] = None
    role: str
    created_at: datetime


class UserRoleUpdate(BaseModel):
    role: str


class SessionCreate(BaseModel):
    name: str
    track: str
    status: str = "active"


class SessionUpdate(BaseModel):
    name: Optional[str] = None
    track: Optional[str] = None
    status: Optional[str] = None


class SessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    track: str
    status: str
    created_at: datetime
    created_by: Optional[int] = None


class TelemetryCreate(BaseModel):
    session_id: int
    car_number: int
    speed: float
    rpm: int
    gear: int
    engine_temp: float
    tire_wear: float


class TelemetryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int
    car_number: int
    speed: float
    rpm: int
    gear: int
    engine_temp: float
    tire_wear: float
    timestamp: datetime