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
from ..services import allocation

router = APIRouter(prefix="/devices", tags=["devices"])

@router.post("/events", response_model=schemas.DeviceEventRead)
def ingest_event(payload: schemas.DeviceEventCreate, db: Session = Depends(get_db)):
    ev = models.DeviceEvent(device_id=payload.device_id, event_type=payload.event_type, payload=payload.payload)
    db.add(ev); db.commit(); db.refresh(ev)
    return ev

@router.post("/entry/arrive", response_model=schemas.AssignmentRead)
def vehicle_arrival(plate: str, priority: int = 0, db: Session = Depends(get_db)):
    vehicle = db.query(models.Vehicle).filter(models.Vehicle.plate == plate.upper()).first()
    if not vehicle:
        # auto-register for demo
        vehicle = models.Vehicle(plate=plate.upper())
        db.add(vehicle); db.commit(); db.refresh(vehicle)
    asg = models.Assignment(vehicle_id=vehicle.id, priority=priority)
    db.add(asg); db.commit(); db.refresh(asg)
    asg = allocation.allocate_or_queue(db, asg, entry_ref=(0,0), queue_capacity=10)
    return asg

@router.post("/mechanical/parked/{assignment_id}", response_model=schemas.AssignmentRead)
def mark_parked(assignment_id: int, db: Session = Depends(get_db)):
    asg = db.get(models.Assignment, assignment_id)
    if not asg:
        raise HTTPException(404, "Assignment not found")
    asg = allocation.mark_parked(db, asg)
    return asg

@router.post("/exit/retrieve/{assignment_id}", response_model=schemas.AssignmentRead)
def retrieve(assignment_id: int, db: Session = Depends(get_db)):
    asg = db.get(models.Assignment, assignment_id)
    if not asg:
        raise HTTPException(404, "Assignment not found")
    asg = allocation.retrieve_vehicle(db, asg)
    return asg
