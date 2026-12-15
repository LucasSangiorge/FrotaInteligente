"""Formato dos veículos nas respostas da API (e nas tools do agente)."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from frota.vehicles.models import VehicleStatus, VehicleType


class VehicleRead(BaseModel):
    """Um veículo como a API devolve."""

    # Permite criar o schema direto do objeto do SQLAlchemy:
    # VehicleRead.model_validate(vehicle)
    model_config = ConfigDict(from_attributes=True)

    id: int
    plate: str
    internal_code: str
    vehicle_type: VehicleType
    brand: str
    model: str
    year: int
    odometer_km: int
    status: VehicleStatus
    created_at: datetime
