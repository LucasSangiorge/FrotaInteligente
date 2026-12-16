"""Tabela de veículos da frota (caminhões e ônibus)."""

from datetime import datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, String, func
from sqlalchemy.orm import Mapped, mapped_column

from frota.core.database import Base


class VehicleType(StrEnum):
    TRUCK = "truck"
    BUS = "bus"


class VehicleStatus(StrEnum):
    ACTIVE = "active"  # rodando
    MAINTENANCE = "maintenance"  # parado na oficina
    INACTIVE = "inactive"  # fora de operação (vendido, sinistro...)


def _enum_values(enum_class: type[StrEnum]) -> list[str]:
    # grava no banco o valor "truck", não o nome do membro ("TRUCK")
    return [member.value for member in enum_class]


class Vehicle(Base):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(primary_key=True)
    plate: Mapped[str] = mapped_column(String(7), unique=True)
    internal_code: Mapped[str] = mapped_column(String(20), unique=True)
    vehicle_type: Mapped[VehicleType] = mapped_column(
        Enum(
            VehicleType,
            native_enum=False,
            values_callable=_enum_values,
            create_constraint=True,
            length=20,
        )
    )
    brand: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(50))
    year: Mapped[int]
    odometer_km: Mapped[int]
    status: Mapped[VehicleStatus] = mapped_column(
        Enum(
            VehicleStatus,
            native_enum=False,
            values_callable=_enum_values,
            create_constraint=True,
            length=20,
        ),
        default=VehicleStatus.ACTIVE,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
