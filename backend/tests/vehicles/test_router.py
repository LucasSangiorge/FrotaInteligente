"""Testes das rotas HTTP de veículos."""

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from frota.vehicles.models import VehicleStatus


def test_list_vehicles_returns_json(client: TestClient, session: Session, make_vehicle):
    session.add(make_vehicle("CAM-001"))
    session.flush()

    response = client.get("/vehicles")

    assert response.status_code == 200
    assert response.json()[0]["internal_code"] == "CAM-001"


def test_list_vehicles_filters_by_status(
    client: TestClient, session: Session, make_vehicle
):
    session.add_all(
        [
            make_vehicle("CAM-001"),
            make_vehicle("CAM-002", status=VehicleStatus.MAINTENANCE),
        ]
    )
    session.flush()

    response = client.get("/vehicles", params={"status": "maintenance"})

    assert [v["internal_code"] for v in response.json()] == ["CAM-002"]


def test_list_vehicles_rejects_invalid_status(client: TestClient):
    response = client.get("/vehicles", params={"status": "quebrado"})

    assert response.status_code == 422


def test_get_vehicle_returns_the_vehicle(
    client: TestClient, session: Session, make_vehicle
):
    session.add(make_vehicle("CAM-001"))
    session.flush()

    response = client.get("/vehicles/cam-001")

    assert response.status_code == 200
    assert response.json()["plate"] == "CAM001"


def test_get_vehicle_returns_404_when_missing(client: TestClient):
    response = client.get("/vehicles/CAM-999")

    assert response.status_code == 404
