from fastapi import APIRouter, Depends, status
from app.api.deps import get_simulation_service
from app.schemas.simulation import SimulationRequest, SimulationResponse
from app.services.simulation_service import SimulationService

router = APIRouter()


@router.post(
    "",
    response_model=SimulationResponse,
    status_code=status.HTTP_200_OK,
    summary="Trigger Fault Simulation",
    description=(
        "Simulates abnormal operational conditions on a target machine twin (e.g. 'overheating', "
        "'excessive_vibration', 'bearing_wear', 'power_surge', 'reset_normal'). "
        "The generated telemetry is ingested into the live pipeline and evaluated by AI in real time."
    ),
)
def trigger_fault_simulation(
    request: SimulationRequest,
    service: SimulationService = Depends(get_simulation_service),
):
    return service.run_fault_simulation(request)
