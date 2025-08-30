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

router = APIRouter(prefix="/vehicles", tags=["vehicles"])

@router.post("", response_model=schemas.VehicleRead)
def register_vehicle(payload: schemas.VehicleCreate, db: Session = Depends(get_db)):
    v = models.Vehicle(plate=payload.plate.upper(), tag_rfid=payload.tag_rfid, vclass=payload.vclass)
    db.add(v); db.commit(); db.refresh(v)
    return v

@router.get("", response_model=list[schemas.VehicleRead])
def list_vehicles(db: Session = Depends(get_db)):
    return db.query(models.Vehicle).order_by(models.Vehicle.created_at.desc()).all()
