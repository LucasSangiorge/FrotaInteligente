# FrotaInteligente

Assistente de IA para gestão de frotas: o gestor pergunta em português sobre veículos, motoristas, viagens, abastecimentos e manutenções, e o assistente responde com dados do sistema e com os procedimentos internos da empresa.

> Em construção. A visão completa do projeto está em [docs/history.md](docs/history.md) e o andamento em [docs/ROADMAP.md](docs/ROADMAP.md).

## Stack

Python 3.14 · FastAPI · SQLAlchemy · Alembic · PostgreSQL + pgvector · LangChain · LangGraph · Gemini · Pytest · Ruff · uv · Docker Compose · GitHub Actions

## Estrutura

```
FrotaInteligente/
├── backend/
│   ├── src/frota/       # código da API, organizado por domínio
│   │   ├── main.py      #   cria o app e registra as rotas
│   │   └── core/        #   configurações e conexão com o banco
│   ├── migrations/      # migrations do Alembic
│   ├── tests/           # espelha src/frota/
│   ├── pyproject.toml   # dependências, Ruff, pytest e Alembic
│   └── Dockerfile
├── docs/                # visão do projeto e roadmap
├── .github/workflows/   # CI
└── compose.yaml         # PostgreSQL + pgvector e API
```

Cada domínio do negócio (veículos, motoristas, viagens...) ganha sua própria pasta em `src/frota/`, com models, schemas, regras e rotas juntos.

## Rodando localmente

Pré-requisitos: [uv](https://docs.astral.sh/uv/) e Docker Desktop aberto.

```bash
cd backend
uv sync                         # cria o .venv e instala tudo (versões do uv.lock)
cp .env.example .env            # troque a senha do banco
docker compose up -d db         # sobe o PostgreSQL com pgvector
uv run alembic upgrade head     # aplica as migrations
uv run fastapi dev src/frota/main.py   # API em http://127.0.0.1:8000/docs
uv run pytest                   # testes
uv run ruff check . && uv run ruff format .
docker compose down             # desliga (os dados ficam salvos)
```

Para subir a API dentro do Docker, como em produção: `docker compose up -d --build`.
