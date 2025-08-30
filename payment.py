"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

import uuid
from sqlalchemy.orm import Session
from ..models import Transaction

def create_payment(db: Session, amount: float, currency: str, vehicle_plate: str) -> Transaction:
    ref = f"PAY-{uuid.uuid4().hex[:10].upper()}"
    tx = Transaction(amount=amount, currency=currency, reference=ref, vehicle_plate=vehicle_plate, settled=True)
    db.add(tx); db.commit(); db.refresh(tx)
    return tx
