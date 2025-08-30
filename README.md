# APS — Automated Parking Service (Real-World Oriented Prototype)

This repository is a production-style **FastAPI** backend that implements a realistic Automated Parking Service (APS) aligned with the attached research (systems/queuing/control/optimization/communication foundations).

## Features
- **Vehicle identification** (stub ANPR + RFID token simulation)
- **Slot allocation optimizer** with **priority**, **finite-queue** handling, and **time-dependent arrivals** support
- **Reservations** + **walk‑in arrivals**
- **Payments** (mock QR / tokenized flow; easily swappable to a real gateway or blockchain module)
- **Hardware abstraction** (controllers for lifts, shuttles, turntables) + mock driver for local testing
- **Queueing analytics** (M/M/1 and M/M/c KPIs) for **design-time** and **runtime** insight
- **Events stream** for devices via REST (MQTT-ready hook)
- **SQLite** out of the box (swap to Postgres by changing the URL)

> This code is clean, documented, and **extensible for real deployments**.
> You can run it now and gradually connect real devices, ANPR cameras, and payment processors.

## Quickstart

```bash
cd aps
pip install -r requirements.txt
uvicorn app.main:app --reload
```
### Seed demo data
```bash
python scripts/seed.py
```

## Architecture Overview

- `app/main.py` — FastAPI app wiring, routers, startup hooks
- `app/database.py` — SQLAlchemy engine/session and DB URL
- `app/models.py` — ORM entities (Slots, Vehicles, Reservations, Transactions, Events)
- `app/schemas.py` — Pydantic models
- `app/routers/*` — REST endpoints (vehicles, slots, reservations, payments, devices, analytics)
- `app/services/*`
  - `allocation.py` — Priority-aware allocation with finite-queue fallback
  - `anpr.py` — Simple, pluggable plate reader (stub for demos; replace with real ANPR)
  - `payment.py` — Mock payment flows; interface for real provider
  - `queueing.py` — M/M/1 and M/M/c metrics (utilization, wait, blocking approximations)
  - `simulation.py` — Time-dependent arrivals generator (for testing)
- `app/hardware/*`
  - `controller.py` — Abstract controller for lifts/shuttles/turntables
  - `mock_controller.py` — Mock implementation that logs moves

## Notes
- Real ANPR, MQTT, and payment integrations are exposed as **interfaces**. Swap the mock modules with your provider implementations.
- Slot allocation implements **nearest-free** with **aging**, **reservation priority**, and **EV-priority lane** support.
- Queue capacity **K** protects the entry apron; when full, arrivals are **blocked** (counted in analytics).


