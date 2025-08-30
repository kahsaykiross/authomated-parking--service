"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas
from ..services.payment import create_payment

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("", response_model=schemas.TransactionRead)
def pay(payload: schemas.TransactionCreate, db: Session = Depends(get_db)):
    tx = create_payment(db, payload.amount, payload.currency, payload.vehicle_plate.upper())
    return tx
