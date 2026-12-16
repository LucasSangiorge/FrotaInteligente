"""Regras do domínio de veículos: o que a API e as tools do agente chamam."""

from sqlalchemy.orm import Session

from frota.vehicles import repository
from frota.vehicles.models import Vehicle, VehicleStatus, VehicleType


class VehicleNotFoundError(Exception):
    """O código interno não pertence a nenhum veículo."""

    def __init__(self, internal_code: str) -> None:
        super().__init__(f"Veículo {internal_code} não encontrado.")
        self.internal_code = internal_code


def list_vehicles(
    session: Session,
    vehicle_type: VehicleType | None = None,
    status: VehicleStatus | None = None,
) -> list[Vehicle]:
    """Lista os veículos da frota, com filtros opcionais."""
    return repository.list_vehicles(session, vehicle_type=vehicle_type, status=status)


def get_vehicle(session: Session, internal_code: str) -> Vehicle:
    """Devolve o veículo pelo código interno; lança erro se não existir."""
    vehicle = repository.get_vehicle_by_code(session, internal_code.upper())
    if vehicle is None:
        raise VehicleNotFoundError(internal_code)
    return vehicle
