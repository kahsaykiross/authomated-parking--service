"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/slots", tags=["slots"])

@router.post("", response_model=schemas.SlotRead)
def create_slot(payload: schemas.SlotCreate, db: Session = Depends(get_db)):
    s = models.Slot(code=payload.code, level=payload.level, x=payload.x, y=payload.y, type=payload.type)
    db.add(s); db.commit(); db.refresh(s)
    return s

@router.get("", response_model=list[schemas.SlotRead])
def list_slots(db: Session = Depends(get_db)):
    return db.query(models.Slot).order_by(models.Slot.level, models.Slot.code).all()
