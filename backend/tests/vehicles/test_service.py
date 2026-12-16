"""Testes das regras do domínio de veículos."""

import pytest
from sqlalchemy.orm import Session

from frota.vehicles import service
from frota.vehicles.models import Vehicle, VehicleStatus, VehicleType


def make_vehicle(code: str) -> Vehicle:
    return Vehicle(
        plate=code.replace("-", ""),
        internal_code=code,
        vehicle_type=VehicleType.TRUCK,
        brand="Volvo",
        model="FH 540",
        year=2022,
        odometer_km=150_000,
        status=VehicleStatus.ACTIVE,
    )


def test_get_vehicle_accepts_lowercase_code(session: Session):
    session.add(make_vehicle("CAM-001"))
    session.flush()

    vehicle = service.get_vehicle(session, "cam-001")

    assert vehicle.internal_code == "CAM-001"


def test_get_vehicle_raises_when_missing(session: Session):
    with pytest.raises(service.VehicleNotFoundError) as error:
        service.get_vehicle(session, "CAM-999")

    assert error.value.internal_code == "CAM-999"
