from fastapi import APIRouter, Depends, Query
from app.api.deps import get_prediction_service
from app.schemas.prediction import PredictionResponse, PredictionHistoryResponse
from app.services.prediction_service import PredictionService

router = APIRouter()


@router.get(
    "/{machine_id}",
    response_model=PredictionResponse,
    summary="Get Latest Machine Risk Score & AI Prediction",
    description=(
        "Returns the latest AI anomaly diagnosis, risk score (0-100), severity level, "
        "explainable root cause reason, and prescriptive maintenance action."
    ),
)
def get_latest_prediction(
    machine_id: str,
    service: PredictionService = Depends(get_prediction_service),
):
    return service.get_latest_prediction(machine_id)


@router.get(
    "/{machine_id}/history",
    response_model=PredictionHistoryResponse,
    summary="Get Machine Prediction History",
    description="Retrieves the history of AI predictions and risk scores for trend analysis.",
)
def get_prediction_history(
    machine_id: str,
    limit: int = Query(default=50, ge=1, le=500, description="Max records to return"),
    service: PredictionService = Depends(get_prediction_service),
):
    return service.get_prediction_history(machine_id, limit=limit)
