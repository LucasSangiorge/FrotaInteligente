"""Fixtures compartilhadas: banco de teste separado do de desenvolvimento."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

import frota.vehicles.models  # noqa: F401  (registra a tabela vehicles no Base)
from frota.core.config import get_settings
from frota.core.database import Base, get_session
from frota.main import app


@pytest.fixture(scope="session")
def engine() -> Iterator[Engine]:
    """Cria o banco frota_test (se não existir) e as tabelas, uma vez por rodada."""
    main_url = make_url(get_settings().database_url)
    test_url = main_url.set(database=f"{main_url.database}_test")

    # CREATE DATABASE não pode rodar dentro de transação: por isso AUTOCOMMIT
    admin = create_engine(main_url, isolation_level="AUTOCOMMIT")
    with admin.connect() as connection:
        exists = connection.scalar(
            text("SELECT 1 FROM pg_database WHERE datname = :name"),
            {"name": test_url.database},
        )
        if not exists:
            connection.execute(text(f'CREATE DATABASE "{test_url.database}"'))
    admin.dispose()

    engine = create_engine(test_url)
    # Recria as tabelas do zero a cada rodada, a partir dos models
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    """Uma sessão por teste: tudo o que o teste gravar é desfeito no fim."""
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(
            bind=connection, join_transaction_mode="create_savepoint"
        ) as session:
            yield session
        transaction.rollback()


@pytest.fixture
def client(session: Session) -> Iterator[TestClient]:
    """Cliente HTTP de teste: as rotas usam a sessão do teste, não a do banco real."""
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()
