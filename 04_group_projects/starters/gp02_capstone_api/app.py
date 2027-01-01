"""Pre-written FastAPI REST API for Group Project 2 (Final Capstone).

Students do NOT need to modify this file for core requirements.
Implement the functions in `handlers.py` so these endpoints serve your
SQLite/Pandas KPIs, data-cleaning audit, model bake-off metrics, and
live Scikit-learn predictions.

Run locally with Poetry:
    poetry run uvicorn app:app --reload
Then open Swagger UI at:
    http://127.0.0.1:8000/docs
"""

from typing import Any, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

import handlers

app = FastAPI(
    title="Data Track Final Capstone REST API",
    description=(
        "Pre-written FastAPI serving layer for Group Project 2 (GP-02). "
        "Works with any capstone track (Credit Risk, Urban Mobility, or Customer Churn)."
    ),
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# Track-Agnostic Request Schemas (Pydantic)
# ---------------------------------------------------------------------------


class PredictionRequest(BaseModel):
    """Single-record prediction payload using feature name -> value mapping."""

    features: dict[str, Any] = Field(
        ...,
        examples=[
            {
                "person_age": 29,
                "person_income": 58000,
                "loan_amnt": 8500,
                "loan_intent": "EDUCATION",
            }
        ],
    )


class BatchPredictionRequest(BaseModel):
    """Batch prediction payload accepting a list of feature dictionaries."""

    records: list[dict[str, Any]] = Field(..., min_length=1)


# ---------------------------------------------------------------------------
# Helper: Consistent Error Mapping
# ---------------------------------------------------------------------------


def _call_handler(fn, *args, **kwargs) -> Any:
    """Invoke a student handler and convert standard Python errors into HTTP responses."""
    try:
        return fn(*args, **kwargs)
    except NotImplementedError as exc:
        raise HTTPException(status_code=501, detail=str(exc)) from exc
    except KeyError as exc:
        raise HTTPException(status_code=400, detail=f"Missing required feature or field: {exc}") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=f"Required data or model artifact not found: {exc}") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Unexpected error ({type(exc).__name__}): {exc}") from exc


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    """Verify that the Capstone API server is running."""
    return {"status": "ok", "service": "capstone-data-api"}


@app.get("/kpis", tags=["Analytics & Data"])
def get_business_kpis(
    segment: Optional[str] = Query(
        default=None,
        description="Optional segment filter (e.g., region, loan grade, contract type, or season)",
    ),
) -> dict[str, Any]:
    """Return key business KPIs computed via your SQLite / Pandas layer."""
    return _call_handler(handlers.get_business_kpis, segment=segment)


@app.get("/data/audit", tags=["Analytics & Data"])
def get_cleaning_audit() -> dict[str, Any]:
    """Return before/after metrics from your 4-stage Pandas data-cleaning pipeline."""
    return _call_handler(handlers.get_cleaning_audit)


@app.get("/model/metrics", tags=["Machine Learning"])
def get_model_comparison() -> dict[str, Any]:
    """Return the 3-model evaluation comparison table and selected champion model."""
    return _call_handler(handlers.get_model_comparison)


@app.get("/model/feature-importance", tags=["Machine Learning"])
def get_feature_importance(
    top_n: int = Query(default=10, ge=1, le=50, description="Number of top features to return"),
) -> list[dict[str, Any]]:
    """Return the top predictive features driving your champion model."""
    return _call_handler(handlers.get_feature_importance, top_n=top_n)


@app.post("/predict", tags=["Machine Learning"])
def predict_single(payload: PredictionRequest) -> dict[str, Any]:
    """Run preprocessing + trained Scikit-learn model on a single input record."""
    return _call_handler(handlers.predict_single, payload.features)


@app.post("/predict/batch", tags=["Machine Learning"])
def predict_batch(payload: BatchPredictionRequest) -> dict[str, Any]:
    """Run preprocessing + trained Scikit-learn model on multiple records at once."""
    return _call_handler(handlers.predict_batch, payload.records)
