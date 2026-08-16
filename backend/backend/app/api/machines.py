from fastapi import APIRouter, Depends, status
from app.api.deps import get_machine_service
from app.schemas.machine import MachineListResponse, MachineResponse, MachineCreate
from app.services.machine_service import MachineService

router = APIRouter()


@router.get(
    "",
    response_model=MachineListResponse,
    summary="Get All Monitored Machines",
    description="Retrieves a list of all machine digital twins with current health statuses, risk scores, and telemetry.",
)
def get_machines(
    service: MachineService = Depends(get_machine_service),
):
    return service.get_all_machines()


@router.get(
    "/{machine_id}",
    response_model=MachineResponse,
    summary="Get Machine Details by ID",
    description="Fetches detailed digital twin metadata, telemetry, and health status for a specific machine ID.",
)
def get_machine(
    machine_id: str,
    service: MachineService = Depends(get_machine_service),
):
    return service.get_machine_by_id(machine_id)


@router.post(
    "",
    response_model=MachineResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register Machine Twin",
    description="Registers a new machine into the digital twin inventory.",
)
def register_machine(
    machine_data: MachineCreate,
    service: MachineService = Depends(get_machine_service),
):
    return service.register_machine(machine_data)
