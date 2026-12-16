"""Como o Alembic conecta no banco e descobre as tabelas.

A URL vem das configurações do projeto (.env), não de um alembic.ini: assim
local, CI e produção usam a mesma fonte, e nenhuma senha fica em arquivo.
"""

import logging

from alembic import context
from sqlalchemy import create_engine, pool

import frota.vehicles.models  # noqa: F401
from frota.core.config import get_settings
from frota.core.database import Base

# Importe aqui os models de cada domínio, para o --autogenerate enxergar as
# tabelas. Exemplo: import frota.vehicles.models  # noqa: F401

logging.basicConfig(format="%(levelname)-5.5s [%(name)s] %(message)s")
logging.getLogger("alembic").setLevel(logging.INFO)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Gera o SQL sem conectar (alembic upgrade --sql), para revisar antes."""
    context.configure(
        url=get_settings().database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Conecta no banco e aplica as migrations."""
    engine = create_engine(get_settings().database_url, poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
