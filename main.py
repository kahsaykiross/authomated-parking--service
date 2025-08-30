"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from fastapi import FastAPI
from .database import Base, engine
from . import models
from .routers import vehicles, slots, reservations, payments, devices, analytics

app = FastAPI(title="APS — Automated Parking Service", version="1.0.0")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

app.include_router(vehicles.router)
app.include_router(slots.router)
app.include_router(reservations.router)
app.include_router(payments.router)
app.include_router(devices.router)
app.include_router(analytics.router)

@app.get("/")
def root():
    return {"message": "APS backend is running. See /docs for API."}
