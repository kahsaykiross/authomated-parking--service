"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from datetime import datetime, timedelta
from aps.app.database import SessionLocal, engine, Base
from aps.app import models

def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    # Create slots
    if db.query(models.Slot).count() == 0:
        for lvl in range(3):
            for i in range(1, 21):
                s = models.Slot(code=f"L{lvl}-S{i:02d}", level=lvl, x=i, y=lvl*2, type=models.SlotType.EV if i % 5 == 0 else models.SlotType.STANDARD)
                db.add(s)
        db.commit()
    # Demo reservation
    res = models.Reservation(vehicle_plate="ABC123", slot_code=None, start_time=datetime.utcnow(), end_time=datetime.utcnow()+timedelta(hours=2), paid=True)
    db.add(res); db.commit()
    db.close()
    print("Seed complete.")

if __name__ == "__main__":
    run()
