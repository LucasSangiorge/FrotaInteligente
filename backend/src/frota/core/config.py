"""Configurações lidas do .env (local) ou das variáveis de ambiente (produção)."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"

    postgres_user: str = "frota"
    # SecretStr esconde o valor em print e logs
    postgres_password: SecretStr = SecretStr("")
    postgres_db: str = "frota"
    # Fora do Docker: 127.0.0.1:5434 (porta publicada pelo Compose; a 5433 é do
    # SaudeVigia). Dentro do Compose, a API sobrescreve com db:5432.
    db_host: str = "127.0.0.1"
    db_port: int = 5434
    # Local: prefer. Produção (banco gerenciado): require, só com SSL
    db_sslmode: str = "prefer"

    # Gemini. Vazia por padrão: os testes usam um LLM falso e o CI não tem a chave
    google_api_key: SecretStr = SecretStr("")

    @property
    def database_url(self) -> str:
        # URL.create escapa caracteres especiais da senha (@, :, /...)
        return URL.create(
            "postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.db_host,
            port=self.db_port,
            database=self.postgres_db,
            query={"sslmode": self.db_sslmode},
        ).render_as_string(hide_password=False)


@lru_cache
def get_settings() -> Settings:
    """Lê o .env uma vez só. Nos testes, dá para trocar por outra configuração."""
    return Settings()
