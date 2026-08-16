from app.core.errors import MachineNotFoundError
from app.integrations.database.interface import DatabaseRepositoryInterface
from app.schemas.prediction import PredictionResponse, PredictionHistoryResponse


class PredictionService:
    def __init__(self, repository: DatabaseRepositoryInterface):
        self._repo = repository

    def get_latest_prediction(self, machine_id: str) -> PredictionResponse:
        machine = self._repo.get_machine(machine_id)
        if not machine:
            raise MachineNotFoundError(machine_id)

        prediction = self._repo.get_latest_prediction(machine_id)
        if not prediction:
            raise MachineNotFoundError(machine_id)
        return prediction

    def get_prediction_history(self, machine_id: str, limit: int = 50) -> PredictionHistoryResponse:
        machine = self._repo.get_machine(machine_id)
        if not machine:
            raise MachineNotFoundError(machine_id)

        predictions = self._repo.get_prediction_history(machine_id, limit=limit)
        return PredictionHistoryResponse(
            machine_id=machine_id,
            count=len(predictions),
            predictions=predictions,
        )
