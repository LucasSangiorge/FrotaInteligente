"""Conexão com o PostgreSQL e a classe base dos models.

Cada domínio (vehicles, drivers...) define seus models herdando de `Base`.
As rotas recebem uma sessão por requisição com `Depends(get_session)`.
"""

from collections.abc import Iterator

from sqlalchemy import MetaData, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from frota.core.config import get_settings

# Nomes previsíveis para chaves e índices (pk_vehicles, fk_trips_vehicle_id...).
# Sem isso o banco inventa nomes, e as migrations ficam difíceis de desfazer.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)


# create_engine não conecta ainda: a conexão abre na primeira consulta.
# pool_pre_ping testa a conexão antes de usar (o banco pode ter derrubado ela).
engine = create_engine(get_settings().database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


def get_session() -> Iterator[Session]:
    """Uma sessão por requisição, fechada sozinha no fim (o `with`)."""
    with SessionLocal() as session:
        yield session
