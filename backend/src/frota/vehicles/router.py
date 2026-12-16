"""Rotas HTTP de veículos: só leitura (gravar é papel do agente, com aprovação)."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from frota.core.database import get_session
from frota.vehicles import service
from frota.vehicles.models import VehicleStatus, VehicleType
from frota.vehicles.schemas import VehicleRead

router = APIRouter(prefix="/vehicles", tags=["vehicles"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[VehicleRead])
def list_vehicles(
    session: SessionDep,
    vehicle_type: VehicleType | None = None,
    status: VehicleStatus | None = None,
):
    """Lista os veículos, com filtros opcionais por tipo de situação."""
    return service.list_vehicles(session, vehicle_type=vehicle_type, status=status)


@router.get("/{internal_code}", response_model=VehicleRead)
def get_vehicle(internal_code: str, session: SessionDep):
    """Detalhe um veículo pelo código interno (ex.: CAM-001)."""
    try:
        return service.get_vehicle(session, internal_code)
    except service.VehicleNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
