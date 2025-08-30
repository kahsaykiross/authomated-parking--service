"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from ..services.queueing import mm1, mmc

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/mm1")
def analytics_mm1(lambda_rate: float, mu: float):
    return mm1(lambda_rate, mu).__dict__

@router.get("/mmc")
def analytics_mmc(lambda_rate: float, mu: float, c: int):
    return mmc(lambda_rate, mu, c).__dict__

@router.get("/live-kpis")
def live_kpis(db: Session = Depends(get_db)):
    arrivals = db.query(models.Assignment).count()
    queued = db.query(models.Assignment).filter(models.Assignment.status == models.AssignmentStatus.QUEUED).count()
    parked = db.query(models.Assignment).filter(models.Assignment.status == models.AssignmentStatus.PARKED).count()
    blocked = db.query(models.Assignment).filter(models.Assignment.status == models.AssignmentStatus.BLOCKED).count()
    return {"arrivals": arrivals, "queued": queued, "parked": parked, "blocked": blocked}
