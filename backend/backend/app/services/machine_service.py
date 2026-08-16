from typing import List
from app.core.errors import MachineNotFoundError
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.schemas.machine import MachineResponse, MachineListResponse, MachineCreate


class MachineService:
    def __init__(self, repository: DatabaseRepositoryInterface):
        self._repo = repository

    def get_all_machines(self) -> MachineListResponse:
        machines = self._repo.get_all_machines()
        return MachineListResponse(total=len(machines), machines=machines)

    def get_machine_by_id(self, machine_id: str) -> MachineResponse:
        machine = self._repo.get_machine(machine_id)
        if not machine:
            raise MachineNotFoundError(machine_id)
        return machine

    def register_machine(self, machine_data: MachineCreate) -> MachineResponse:
        machine = MachineResponse(
            machine_id=machine_data.machine_id,
            name=machine_data.name,
            type=machine_data.type,
            location=machine_data.location,
        )
        return self._repo.save_machine(machine)
