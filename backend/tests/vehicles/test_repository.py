"""Testes das consultas de veículos, no banco de teste."""

from sqlalchemy.orm import Session

from frota.vehicles import repository
from frota.vehicles.models import Vehicle, VehicleStatus, VehicleType


def make_vehicle(code: str, **overrides) -> Vehicle:
    """Cria um veículo válido; o teste muda só o que importa para ele."""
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


def test_list_vehicles_returns_all_ordered_by_code(session: Session):
    session.add_all([make_vehicle("CAM-002"), make_vehicle("CAM-001")])
    session.flush()

    vehicles = repository.list_vehicles(session)

    assert [v.internal_code for v in vehicles] == ["CAM-001", "CAM-002"]


def test_list_vehicles_filters_by_type(session: Session):
    session.add_all(
        [
            make_vehicle("CAM-001"),
            make_vehicle("ONI-001", vehicle_type=VehicleType.BUS),
        ]
    )
    session.flush()

    vehicles = repository.list_vehicles(session, vehicle_type=VehicleType.BUS)

    assert [v.internal_code for v in vehicles] == ["ONI-001"]


def test_list_vehicles_filters_by_status(session: Session):
    session.add_all(
        [
            make_vehicle("CAM-001"),
            make_vehicle("CAM-002", status=VehicleStatus.MAINTENANCE),
        ]
    )
    session.flush()

    vehicles = repository.list_vehicles(session, status=VehicleStatus.MAINTENANCE)

    assert [v.internal_code for v in vehicles] == ["CAM-002"]


def test_get_vehicle_by_code_returns_the_vehicle(session: Session):
    session.add(make_vehicle("CAM-001"))
    session.flush()

    vehicle = repository.get_vehicle_by_code(session, "CAM-001")

    assert vehicle is not None
    assert vehicle.internal_code == "CAM-001"


def test_get_vehicle_by_code_returns_none_when_missing(session: Session):
    assert repository.get_vehicle_by_code(session, "CAM-999") is None
