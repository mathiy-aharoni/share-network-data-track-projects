# Group Project 1: EcoRide — Urban Bike-Sharing Operations Platform

**Placement:** End of Module 1 (After **Python Fundamentals**, Weeks 1–5)  
**Team Size:** 3–4 students  
**Estimated Duration:** 1–2 weeks  
**Topics Integrated:** Everything from Weeks 1–5 — Variables & Control Flow, Collections (`list`, `tuple`, `set`, `dict`), Modular Functions & Scope, OOP & Inheritance, Local Environment (`venv`, `requirements.txt`, `.env`), File I/O (`pathlib`, `with`, JSON, CSV), Comprehensions, `*args`/`**kwargs`, Exception Handling, and Unit Testing

---

## Scenario

**EcoRide** is launching an urban bike-sharing network across Amsterdam, Rotterdam, and Utrecht. They need a working, modular **Operations Management REST API** written in Python so station managers and mobile apps can manage a fleet of standard bikes, e-bikes, and cargo bikes, register riders, run rentals and returns with dynamic pricing, persist all fleet and trip history to JSON/CSV, and pull live operations reports.

To keep your focus on core Python and OOP (without getting stuck on web-framework boilerplate), you are provided with a **pre-written FastAPI server** ([app.py](./starters/gp01_ecoride_api/app.py)) and a method stub file ([handlers.py](./starters/gp01_ecoride_api/handlers.py)). All HTTP routes, request validation, Swagger docs (`/docs`), and HTTP error codes are already wired up—your team's job is to build the underlying Python modules and implement the methods inside `handlers.py`!

Unlike the solo **FinTrack** tickets (`PF-101`–`PF-105`), this project is built **from scratch as a team**—meaning you must agree on shared interfaces (class names, method signatures, and JSON schema) on Day 1 so every teammate's module plugs together cleanly.

---

## Jira Epic & Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `GP-01` |
| **Epic** | Python Fundamentals Team Capstone |
| **Priority** | Critical |
| **Assignee** | Team of 3–4 Students |
| **Summary** | Collaboratively design, build, test, and demo a persistent OOP bike-sharing operations platform in Python |

---

## Recommended Team Roles (3–4 Members)

Every team member must own a distinct module and write unit tests for their own code (for a 3-person team, combine Roles 3 & 4):

| Role | Owned Module(s) | Core Responsibilities |
|---|---|---|
| **1. Fleet & OOP Architect** | `models/vehicles.py`, `models/stations.py` | Design base `Vehicle` class, subclasses (`StandardBike`, `EBike`, `CargoBike`), `Station` capacity/docking logic, and custom exceptions |
| **2. Trips & Pricing Engineer** | `models/rider.py`, `services/rental_service.py` | Implement rider registration, checkout/return workflows, duration-based pricing, battery/maintenance checks, and promo/membership discounts |
| **3. Persistence & Analytics Lead** | `storage/repository.py`, `services/reports.py` | Build `pathlib`-based JSON save/load, CSV trip-history export, comprehension-driven KPI reports, and `*args`/`**kwargs` fleet search |
| **4. API Integration & QA Lead** | `handlers.py`, `tests/` | Wire the pre-written FastAPI `app.py` to all team modules via `handlers.py`, manage `.env` configuration, write FastAPI `TestClient` + integration tests, and run the live Swagger demo |

---

## Functional Requirements

### 1. Shared Architecture, Local Environment & Pre-Written FastAPI Setup
- Copy the starter files from [`starters/gp01_ecoride_api/`](./starters/gp01_ecoride_api/) (`app.py`, `handlers.py`, `requirements.txt`) into your team repository and set up a clean multi-file layout (`models/`, `services/`, `storage/`, `tests/`, `data/`) inside a virtual environment (`.venv`).
- Install dependencies (`pip install -r requirements.txt`) and verify the server boots immediately via `uvicorn app:app --reload` (open `http://127.0.0.1:8000/docs` and test `GET /health`).
- Configure runtime settings via `.env` and `.env.example` (e.g., `ECORIDE_CURRENCY=EUR`, `ECORIDE_LATE_FEE_PER_MIN=0.35`, `ECORIDE_LOW_BATTERY_THRESHOLD=20`).
- Define a **Team Interface Contract** (`ARCHITECTURE.md` — 1 page max) on Day 1 agreeing on exact class attributes, method signatures, and the JSON file structure before splitting up work.

### 2. OOP Fleet & Station Model
- **Base `Vehicle` class:** Attributes for `vehicle_id`, `status` (`"available"`, `"rented"`, `"maintenance"`), `base_rate_per_min`, `total_rides` (instance), and `total_fleet_count` (class attribute).
- **At least 3 subclasses using inheritance & `super()`:**
  - `StandardBike(Vehicle)`: Lowest per-minute rate; no battery required.
  - `EBike(Vehicle)`: Tracks `battery_pct` (0–100); cannot be rented if `battery_pct < LOW_BATTERY_THRESHOLD`; consumes battery per minute ridden and supports a `recharge()` method.
  - `CargoBike(Vehicle)`: Tracks `max_load_kg`; applies a higher unlock fee + per-minute rate.
- **`Station` class:** Tracks `station_id`, `name`, `city`, `capacity`, and docked vehicles. Prevents docking when a station is full or checking out a bike that isn't docked there.

### 3. Rental Lifecycle & Business Logic
- **Start Ride:** Validate rider exists and is active, vehicle is `"available"` (and charged if `EBike`), and remove vehicle from origin station.
- **End Ride:** Validate destination station has an open dock, compute trip duration & total cost (with membership discount or late-return surcharge), update vehicle state/battery, log a `Trip` record with timestamp (`datetime`), and dock the vehicle at the destination station.
- **Custom Exceptions & Automatic HTTP Mapping:** Define and raise meaningful custom exceptions (`VehicleUnavailableError`, `StationFullError`, `LowBatteryError`, `InvalidRiderError`) inside your Python services—the pre-written `app.py` automatically catches them and returns proper HTTP `404` / `409` JSON errors! Handle file/JSON errors gracefully with `try`/`except`/`finally`.

### 4. Persistence, Comprehensions & Flexible Reporting
- **JSON Persistence (`pathlib` + `with`):** Save and reload the entire system state (stations, vehicles with their exact subclass type, riders, and completed trips) cleanly across restarts.
- **CSV Export:** Export all completed trips to `data/exports/trips_report.csv`.
- **Analytics & Search (`reports.py`):**
  - Use **list/dict comprehensions** to compute: total revenue by city, revenue by vehicle type, top 3 busiest stations, and all e-bikes currently below 25% battery needing recharge.
  - Implement `search_vehicles(fleet, **filters)` using **`**kwargs`** (e.g., `city="Amsterdam"`, `vehicle_type="EBike"`, `min_battery=50`, `status="available"`).
  - Implement `register_fleet_batch(station, *vehicles)` using **`*args`**.

### 5. REST API Wiring (`handlers.py`), Testing & Live Swagger Demo
- Implement all **9 pre-wired handler methods** inside `handlers.py` so every endpoint in `app.py` returns real, JSON-serializable data:
  - `GET /stations` → `list_stations()`
  - `GET /vehicles` → `search_vehicles(**filters)`
  - `POST /vehicles/batch` → `register_vehicles_batch(station_id, *vehicles)`
  - `POST /riders` → `register_rider(...)`
  - `POST /rides/start` → `start_ride(...)`
  - `POST /rides/end` → `end_ride(...)`
  - `POST /fleet/recharge` → `recharge_low_battery_bikes()`
  - `GET /reports/summary` → `get_operations_summary()`
  - `POST /reports/export-csv` → `export_trips_csv()`
- Deliver a passing unit & API test suite (`tests/`) with **at least 12 tests** (minimum 3 per team member), including at least **3 endpoint tests** using FastAPI's `TestClient` (verifying happy-path `200`/`201` responses AND a `409` conflict response when trying to rent a low-battery e-bike or dock at a full station).
- Prepare a **7–10 minute live team demo** using Swagger UI (`http://127.0.0.1:8000/docs`) where **every member** explains their module, triggers live API calls, and shows passing tests.

---

## Suggested 1-Week Milestones

1. **Day 1 (Kickoff):** Assign roles, agree on `ARCHITECTURE.md` (classes, JSON format, file paths), and set up a shared GitHub repo (or folder workflow).
2. **Days 2–4 (Build):** Each member develops their assigned module + unit tests independently.
3. **Day 5 (Integration Day):** Merge all modules into `main.py`, test end-to-end persistence and edge cases, and fix interface mismatches.
4. **Day 6–7 (Polish & Demo):** Finalize sample seed data (`seed_data.py`), verify all tests pass from a fresh run, and rehearse the team presentation.

---

## Deliverables

- Complete runnable repository (`app.py`, `handlers.py`, `models/`, `services/`, `storage/`, `tests/`, `requirements.txt`, `.env.example`)
- `ARCHITECTURE.md` (role split + class/JSON contract)
- `README.md` (setup, `uvicorn app:app --reload` launch instructions, and example `curl` or Swagger payloads)
- Live 7–10 minute team demo via Swagger UI (`/docs`)

---

## Stretch Goals (Optional)

- **Tkinter Station Control Panel:** Using the supplementary Tkinter lessons, add a desktop GUI window where an operator can view live bike availability per station, click "Start/End Ride", and trigger "Recharge Low-Battery Fleet".
- **Dynamic Surge Pricing:** Pass a higher-order `pricing_strategy` function into `RentalService` (e.g., standard pricing vs. peak-hour surge vs. eco-commuter discount).
- **Rebalancing Recommender:** Write an alert function that identifies stations above 90% capacity and stations below 15% capacity and prints a suggested van rebalancing route.
