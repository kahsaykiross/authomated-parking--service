"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from .models import SlotType, VehicleClass, AssignmentStatus

class SlotCreate(BaseModel):
    code: str
    level: int = 0
    x: float = 0
    y: float = 0
    type: SlotType = SlotType.STANDARD

class SlotRead(BaseModel):
    id: int
    code: str
    level: int
    x: float
    y: float
    type: SlotType
    occupied: bool
    reserved: bool
    class Config:
        from_attributes = True

class VehicleCreate(BaseModel):
    plate: str
    tag_rfid: Optional[str] = None
    vclass: VehicleClass = VehicleClass.STANDARD

class VehicleRead(BaseModel):
    id: int
    plate: str
    tag_rfid: Optional[str] = None
    vclass: VehicleClass
    created_at: datetime
    class Config:
        from_attributes = True

class ReservationCreate(BaseModel):
    vehicle_plate: str
    slot_code: Optional[str] = None
    start_time: datetime
    end_time: datetime

class ReservationRead(BaseModel):
    id: int
    vehicle_plate: str
    slot_code: Optional[str]
    start_time: datetime
    end_time: datetime
    paid: bool
    class Config:
        from_attributes = True

class AssignmentRead(BaseModel):
    id: int
    vehicle_id: int
    slot_id: Optional[int]
    status: AssignmentStatus
    priority: int
    created_at: datetime
    started_at: Optional[datetime]
    finished_at: Optional[datetime]
    class Config:
        from_attributes = True

class TransactionCreate(BaseModel):
    amount: float
    currency: str = "USD"
    vehicle_plate: str

class TransactionRead(BaseModel):
    id: int
    amount: float
    currency: str
    reference: str
    vehicle_plate: str
    created_at: datetime
    settled: bool
    class Config:
        from_attributes = True

class DeviceEventCreate(BaseModel):
    device_id: str
    event_type: str
    payload: str = ""

class DeviceEventRead(BaseModel):
    id: int
    device_id: str
    event_type: str
    payload: str
    created_at: datetime
    class Config:
        from_attributes = True
