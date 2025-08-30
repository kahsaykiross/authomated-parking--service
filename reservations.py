"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/reservations", tags=["reservations"])

@router.post("", response_model=schemas.ReservationRead)
def create_reservation(payload: schemas.ReservationCreate, db: Session = Depends(get_db)):
    res = models.Reservation(vehicle_plate=payload.vehicle_plate.upper(), slot_code=payload.slot_code, start_time=payload.start_time, end_time=payload.end_time)
    db.add(res); db.commit(); db.refresh(res)
    return res

@router.get("", response_model=list[schemas.ReservationRead])
def list_reservations(db: Session = Depends(get_db)):
    return db.query(models.Reservation).all()
