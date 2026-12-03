# Imagem da API. Duas etapas: `base` instala as dependências; `prod` é o que roda.
# O uv vem de uma imagem oficial pronta (só o executável), sem pip.

FROM python:3.14-slim AS base
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /uvx /bin/
WORKDIR /app
# Compila os .py na instalação (a API sobe mais rápido) e usa o Python da imagem
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=0

FROM base AS prod
# Primeiro só as dependências: enquanto o uv.lock não mudar, o Docker reaproveita
# esta camada do cache e o build fica rápido
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-install-project
# Depois o código (muda a cada commit)
COPY . .
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev
ENV PATH="/app/.venv/bin:$PATH"
# Usuário sem privilégios: se a API for invadida, o atacante não é root
RUN useradd --create-home app
USER app
EXPOSE 8000
# Aplica as migrations pendentes e sobe a API. PORT vem da hospedagem (ex.: Render)
CMD ["sh", "-c", "alembic upgrade head && uvicorn frota.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
