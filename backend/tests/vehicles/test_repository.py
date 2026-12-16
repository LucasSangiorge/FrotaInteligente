"""Testes das consultas de veículos, no banco de teste."""

from sqlalchemy.orm import Session

from frota.vehicles import repository
from frota.vehicles.models import VehicleStatus, VehicleType


def test_list_vehicles_returns_all_ordered_by_code(session: Session, make_vehicle):
    session.add_all([make_vehicle("CAM-002"), make_vehicle("CAM-001")])
    session.flush()

    vehicles = repository.list_vehicles(session)

    assert [v.internal_code for v in vehicles] == ["CAM-001", "CAM-002"]


def test_list_vehicles_filters_by_type(session: Session, make_vehicle):
    session.add_all(
        [
            make_vehicle("CAM-001"),
            make_vehicle("ONI-001", vehicle_type=VehicleType.BUS),
        ]
    )
    session.flush()

    vehicles = repository.list_vehicles(session, vehicle_type=VehicleType.BUS)

    assert [v.internal_code for v in vehicles] == ["ONI-001"]


def test_list_vehicles_filters_by_status(session: Session, make_vehicle):
    session.add_all(
        [
            make_vehicle("CAM-001"),
            make_vehicle("CAM-002", status=VehicleStatus.MAINTENANCE),
        ]
    )
    session.flush()

    vehicles = repository.list_vehicles(session, status=VehicleStatus.MAINTENANCE)

    assert [v.internal_code for v in vehicles] == ["CAM-002"]


def test_get_vehicle_by_code_returns_the_vehicle(session: Session, make_vehicle):
    session.add(make_vehicle("CAM-001"))
    session.flush()

    vehicle = repository.get_vehicle_by_code(session, "CAM-001")

    assert vehicle is not None
    assert vehicle.internal_code == "CAM-001"


def test_get_vehicle_by_code_returns_none_when_missing(session: Session):
    assert repository.get_vehicle_by_code(session, "CAM-999") is None
