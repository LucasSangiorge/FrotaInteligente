"""Consultas ao banco do domínio de veículos"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from frota.vehicles.models import Vehicle, VehicleStatus, VehicleType


def list_vehicles(
    session: Session,
    vehicle_type: VehicleType | None = None,
    status: VehicleStatus | None = None,
) -> list[Vehicle]:
    """Lista os veículos, filtrando por tipo e situação quando informado."""
    query = select(Vehicle).order_by(Vehicle.internal_code)
    if vehicle_type is not None:
        query = query.where(Vehicle.vehicle_type == vehicle_type)
    if status is not None:
        query = query.where(Vehicle.status == status)
    return list(session.scalars(query))


def get_vehicle_by_code(session: Session, internal_code: str) -> Vehicle | None:
    """Busca um veículo pelo código interno(ex: CAM-001); None se não existir."""
    query = select(Vehicle).where(Vehicle.internal_code == internal_code)
    return session.scalar(query)
