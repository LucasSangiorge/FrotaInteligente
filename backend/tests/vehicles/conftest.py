"""Fixtures dos testes de veículos."""

from collections.abc import Callable

import pytest

from frota.vehicles.models import Vehicle, VehicleStatus, VehicleType


@pytest.fixture
def make_vehicle() -> Callable[..., Vehicle]:
    """Fábrica de veículos válidos; o teste muda só o que importa para ele."""

    def _make(code: str, **overrides) -> Vehicle:
        data = {
            "plate": code.replace("-", ""),
            "internal_code": code,
            "vehicle_type": VehicleType.TRUCK,
            "brand": "Volvo",
            "model": "FH 540",
            "year": 2022,
            "odometer_km": 150_000,
            "status": VehicleStatus.ACTIVE,
        }
        data.update(overrides)
        return Vehicle(**data)

    return _make
