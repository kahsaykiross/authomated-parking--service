"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Float, ForeignKey, Boolean, DateTime, Enum, UniqueConstraint, Index
from .database import Base
import enum
from datetime import datetime

class SlotType(str, enum.Enum):
    STANDARD = "STANDARD"
    COMPACT = "COMPACT"
    EV = "EV"
    ACCESSIBLE = "ACCESSIBLE"

class Slot(Base):
    __tablename__ = "slots"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    level: Mapped[int] = mapped_column(Integer, default=0)
    x: Mapped[float] = mapped_column(Float, default=0.0)
    y: Mapped[float] = mapped_column(Float, default=0.0)
    type: Mapped[SlotType] = mapped_column(Enum(SlotType), default=SlotType.STANDARD)
    occupied: Mapped[bool] = mapped_column(Boolean, default=False)
    reserved: Mapped[bool] = mapped_column(Boolean, default=False)

    assignments: Mapped[list["Assignment"]] = relationship(back_populates="slot")

class VehicleClass(str, enum.Enum):
    STANDARD = "STANDARD"
    PRIORITY = "PRIORITY"   # reservation, VIP, emergency, etc.
    EV = "EV"

class Vehicle(Base):
    __tablename__ = "vehicles"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    plate: Mapped[str] = mapped_column(String(32), index=True)
    tag_rfid: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    vclass: Mapped[VehicleClass] = mapped_column(Enum(VehicleClass), default=VehicleClass.STANDARD)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    assignments: Mapped[list["Assignment"]] = relationship(back_populates="vehicle")

class Reservation(Base):
    __tablename__ = "reservations"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    vehicle_plate: Mapped[str] = mapped_column(String(32), index=True)
    slot_code: Mapped[str | None] = mapped_column(String(32), nullable=True)
    start_time: Mapped[datetime] = mapped_column(DateTime, index=True)
    end_time: Mapped[datetime] = mapped_column(DateTime, index=True)
    paid: Mapped[bool] = mapped_column(Boolean, default=False)

    __table_args__ = (
        Index("ix_resv_time_window", "start_time", "end_time"),
    )

class AssignmentStatus(str, enum.Enum):
    QUEUED = "QUEUED"
    PARKING = "PARKING"
    PARKED = "PARKED"
    RETRIEVING = "RETRIEVING"
    EXITED = "EXITED"
    BLOCKED = "BLOCKED"

class Assignment(Base):
    __tablename__ = "assignments"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    vehicle_id: Mapped[int] = mapped_column(ForeignKey("vehicles.id"))
    slot_id: Mapped[int | None] = mapped_column(ForeignKey("slots.id"), nullable=True)
    status: Mapped[AssignmentStatus] = mapped_column(Enum(AssignmentStatus), default=AssignmentStatus.QUEUED)
    priority: Mapped[int] = mapped_column(Integer, default=0)  # higher = sooner
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    started_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    vehicle: Mapped["Vehicle"] = relationship(back_populates="assignments")
    slot: Mapped["Slot"] = relationship(back_populates="assignments")

class Transaction(Base):
    __tablename__ = "transactions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    amount: Mapped[float] = mapped_column(Float)
    currency: Mapped[str] = mapped_column(String(8), default="USD")
    reference: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    vehicle_plate: Mapped[str] = mapped_column(String(32), index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    settled: Mapped[bool] = mapped_column(Boolean, default=False)

class DeviceEvent(Base):
    __tablename__ = "device_events"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    device_id: Mapped[str] = mapped_column(String(64), index=True)
    event_type: Mapped[str] = mapped_column(String(64))
    payload: Mapped[str] = mapped_column(String(1024), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
