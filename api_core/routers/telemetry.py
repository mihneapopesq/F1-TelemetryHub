from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from auth import get_current_user, require_roles
from database import get_db
from models import RaceSession, TelemetryData, User
from schemas import TelemetryCreate, TelemetryOut

router = APIRouter(prefix="/telemetry", tags=["Telemetry"])


@router.get("/{session_id}", response_model=list[TelemetryOut])
def get_telemetry(
    session_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return (
        db.query(TelemetryData)
        .filter(TelemetryData.session_id == session_id)
        .order_by(TelemetryData.timestamp.desc())
        .all()
    )


@router.post("/", response_model=TelemetryOut, status_code=201)
def add_telemetry(
    body: TelemetryCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(["admin", "race_engineer", "mechanic"])),
):
    if not db.query(RaceSession).filter(RaceSession.id == body.session_id).first():
        raise HTTPException(status_code=404, detail="Session not found")
    record = TelemetryData(**body.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record