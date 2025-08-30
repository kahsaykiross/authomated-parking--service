"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from sqlalchemy.orm import Session
from typing import Optional
from math import hypot
from datetime import datetime
from ..models import Slot, Vehicle, Assignment, AssignmentStatus, VehicleClass, SlotType

def _distance(slot: Slot, ref=(0,0)) -> float:
    return hypot(slot.x - ref[0], slot.y - ref[1]) + slot.level * 10.0

def _compat(vehicle: Vehicle, slot: Slot) -> bool:
    if vehicle.vclass == VehicleClass.EV:
        return slot.type in (SlotType.EV, SlotType.STANDARD)
    return True

def find_best_slot(db: Session, vehicle: Vehicle, ref=(0,0)) -> Optional[Slot]:
    q = db.query(Slot).filter(Slot.occupied == False, Slot.reserved == False)
    candidates = [s for s in q if _compat(vehicle, s)]
    if not candidates:
        return None
    # Priority: EV->EV slot, then nearest distance
    if vehicle.vclass == VehicleClass.EV:
        evs = [s for s in candidates if s.type == SlotType.EV]
        if evs:
            candidates = evs
    best = min(candidates, key=lambda s: _distance(s, ref))
    return best

def allocate_or_queue(db: Session, assignment: Assignment, entry_ref=(0,0), queue_capacity:int = 10) -> Assignment:
    """Allocate a slot if available; otherwise keep in QUEUED or mark BLOCKED when K exceeded."""
    queued_count = db.query(Assignment).filter(Assignment.status == AssignmentStatus.QUEUED).count()
    if queued_count >= queue_capacity:
        assignment.status = AssignmentStatus.BLOCKED
        db.add(assignment); db.commit(); db.refresh(assignment)
        return assignment

    vehicle = db.query(Vehicle).get(assignment.vehicle_id)
    best = find_best_slot(db, vehicle, ref=entry_ref)
    if best:
        best.occupied = True
        assignment.slot_id = best.id
        assignment.status = AssignmentStatus.PARKING
        assignment.started_at = datetime.utcnow()
        db.add(best); db.add(assignment); db.commit(); db.refresh(assignment)
        return assignment
    # queue
    assignment.status = AssignmentStatus.QUEUED
    db.add(assignment); db.commit(); db.refresh(assignment)
    return assignment

def mark_parked(db: Session, assignment: Assignment):
    assignment.status = AssignmentStatus.PARKED
    db.add(assignment); db.commit(); db.refresh(assignment)
    return assignment

def retrieve_vehicle(db: Session, assignment: Assignment):
    if assignment.slot_id:
        slot = db.query(Slot).get(assignment.slot_id)
        if slot:
            slot.occupied = False
            db.add(slot)
    assignment.status = AssignmentStatus.EXITED
    assignment.finished_at = datetime.utcnow()
    db.add(assignment); db.commit(); db.refresh(assignment)
    return assignment
