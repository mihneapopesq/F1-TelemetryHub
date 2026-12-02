from fastapi import FastAPI

from database import Base, engine
from routers import sessions, telemetry, users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="F1-TelemetryHub API")

app.include_router(users.router)
app.include_router(sessions.router)
app.include_router(telemetry.router)


@app.get("/health")
def health():
    return {"status": "ok"}