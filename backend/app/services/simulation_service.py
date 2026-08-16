from app.core.errors import MachineNotFoundError
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.integrations.simulator.interface import SimulatorInterface
from app.schemas.simulation import SimulationRequest, SimulationResponse
from app.services.sensor_service import SensorService


class SimulationService:
    def __init__(
        self,
        repository: DatabaseRepositoryInterface,
        simulator_module: SimulatorInterface,
        sensor_service: SensorService,
    ):
        self._repo = repository
        self._simulator = simulator_module
        self._sensor_service = sensor_service

    def run_fault_simulation(self, request: SimulationRequest) -> SimulationResponse:
        # Check machine existence
        machine = self._repo.get_machine(request.machine_id)
        if not machine:
            raise MachineNotFoundError(request.machine_id)

        # Inject fault through simulator adapter contract
        simulated_data = self._simulator.inject_fault(
            machine_id=request.machine_id,
            fault_type=request.fault_type,
        )

        # Pipe simulated telemetry into sensor processing pipeline
        stored_sensor, prediction = self._sensor_service.process_sensor_data(simulated_data)

        return SimulationResponse(
            machine_id=request.machine_id,
            fault_type=request.fault_type,
            simulated_sensor_data=stored_sensor,
            prediction=prediction,
            message=f"Simulated fault '{request.fault_type}' successfully injected into {request.machine_id}",
        )
