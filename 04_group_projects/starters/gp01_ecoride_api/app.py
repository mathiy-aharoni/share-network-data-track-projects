"""Pre-written FastAPI REST API for Group Project 1 (EcoRide).

Students do NOT need to modify this file for core requirements.
Implement the functions in `handlers.py` and connect them to your
OOP models, services, persistence layer, and reports.

Run locally with:
    uvicorn app:app --reload
Then open Swagger UI at:
    http://127.0.0.1:8000/docs
"""

from typing import Any, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

import handlers

app = FastAPI(
    title="EcoRide Operations REST API",
    description=(
        "Pre-written FastAPI wrapper for Group Project 1 (GP-01). "
        "Implement the methods in handlers.py to bring every endpoint to life."
    ),
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# Request Schemas (Pydantic)
# ---------------------------------------------------------------------------


class VehicleIn(BaseModel):
    vehicle_id: str = Field(..., examples=["EB-101"])
    vehicle_type: str = Field(..., examples=["EBike"], description="StandardBike, EBike, or CargoBike")
    base_rate_per_min: float = Field(..., gt=0, examples=[0.25])
    battery_pct: Optional[int] = Field(default=100, ge=0, le=100)
    max_load_kg: Optional[float] = Field(default=None, gt=0)


class BatchVehicleRegisterIn(BaseModel):
    station_id: str = Field(..., examples=["ST-AMS-01"])
    vehicles: list[VehicleIn] = Field(..., min_length=1)


class RiderCreateIn(BaseModel):
    rider_id: str = Field(..., examples=["R-001"])
    name: str = Field(..., examples=["Alex Rivera"])
    email: str = Field(..., examples=["alex@example.com"])
    membership_tier: str = Field(default="standard", examples=["standard", "eco_plus"])


class StartRideIn(BaseModel):
    rider_id: str = Field(..., examples=["R-001"])
    station_id: str = Field(..., examples=["ST-AMS-01"])
    vehicle_id: str = Field(..., examples=["EB-101"])


class EndRideIn(BaseModel):
    trip_id: str = Field(..., examples=["TRIP-001"])
    destination_station_id: str = Field(..., examples=["ST-AMS-02"])
    duration_minutes: float = Field(..., gt=0, examples=[18.5])


# ---------------------------------------------------------------------------
# Helper: Map Student Domain Exceptions to Clean HTTP Status Codes
# ---------------------------------------------------------------------------


def _call_handler(fn, *args, **kwargs) -> Any:
    """Invoke a student handler and map common Python/domain errors to HTTP codes."""
    try:
        return fn(*args, **kwargs)
    except NotImplementedError as exc:
        raise HTTPException(status_code=501, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=f"Resource not found: {exc}") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:  # Map custom EcoRide domain exceptions by name
        err_name = type(exc).__name__
        if err_name in {"InvalidRiderError", "StationNotFoundError", "VehicleNotFoundError", "TripNotFoundError"}:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        if err_name in {"VehicleUnavailableError", "StationFullError", "LowBatteryError"}:
            raise HTTPException(status_code=409, detail=str(exc)) from exc
        raise HTTPException(status_code=500, detail=f"Unexpected error ({err_name}): {exc}") from exc


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    """Verify that the EcoRide API server is running."""
    return {"status": "ok", "service": "ecoride-api"}


@app.get("/stations", tags=["Fleet & Stations"])
def list_stations() -> list[dict[str, Any]]:
    """Return all stations with capacity and docked vehicle counts."""
    return _call_handler(handlers.list_stations)


@app.get("/vehicles", tags=["Fleet & Stations"])
def search_vehicles(
    city: Optional[str] = Query(default=None, description="Filter by station city"),
    vehicle_type: Optional[str] = Query(default=None, description="StandardBike, EBike, or CargoBike"),
    status: Optional[str] = Query(default=None, description="available, rented, or maintenance"),
    min_battery: Optional[int] = Query(default=None, ge=0, le=100, description="Minimum e-bike battery %"),
) -> list[dict[str, Any]]:
    """Search the fleet using optional query filters (maps to your **kwargs search)."""
    filters = {
        k: v
        for k, v in {
            "city": city,
            "vehicle_type": vehicle_type,
            "status": status,
            "min_battery": min_battery,
        }.items()
        if v is not None
    }
    return _call_handler(handlers.search_vehicles, **filters)


@app.post("/vehicles/batch", status_code=201, tags=["Fleet & Stations"])
def register_vehicles_batch(payload: BatchVehicleRegisterIn) -> dict[str, Any]:
    """Register one or more vehicles at a station (maps to your *args batch helper)."""
    vehicle_dicts = [v.model_dump() for v in payload.vehicles]
    return _call_handler(handlers.register_vehicles_batch, payload.station_id, *vehicle_dicts)


@app.post("/riders", status_code=201, tags=["Riders & Trips"])
def register_rider(payload: RiderCreateIn) -> dict[str, Any]:
    """Register a new EcoRide customer."""
    return _call_handler(
        handlers.register_rider,
        rider_id=payload.rider_id,
        name=payload.name,
        email=payload.email,
        membership_tier=payload.membership_tier,
    )


@app.post("/rides/start", status_code=201, tags=["Riders & Trips"])
def start_ride(payload: StartRideIn) -> dict[str, Any]:
    """Start a new trip by checking out an available vehicle from a station."""
    return _call_handler(
        handlers.start_ride,
        rider_id=payload.rider_id,
        station_id=payload.station_id,
        vehicle_id=payload.vehicle_id,
    )


@app.post("/rides/end", tags=["Riders & Trips"])
def end_ride(payload: EndRideIn) -> dict[str, Any]:
    """Complete an active trip, dock the vehicle, calculate fare, and save state."""
    return _call_handler(
        handlers.end_ride,
        trip_id=payload.trip_id,
        destination_station_id=payload.destination_station_id,
        duration_minutes=payload.duration_minutes,
    )


@app.post("/fleet/recharge", tags=["Fleet & Stations"])
def recharge_low_battery_bikes() -> dict[str, Any]:
    """Recharge all e-bikes below the configured battery threshold."""
    return _call_handler(handlers.recharge_low_battery_bikes)


@app.get("/reports/summary", tags=["Reports & Exports"])
def get_operations_summary() -> dict[str, Any]:
    """Return KPIs: revenue by city/vehicle type, top stations, and low-battery alerts."""
    return _call_handler(handlers.get_operations_summary)


@app.post("/reports/export-csv", tags=["Reports & Exports"])
def export_trips_csv() -> dict[str, Any]:
    """Export completed trips to CSV and return the exported file path and row count."""
    return _call_handler(handlers.export_trips_csv)
