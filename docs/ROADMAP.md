# Roadmap — FrotaInteligente

Organização: Jira (espaço FI). Uma branch e um Pull Request por tarefa, com CI verde antes do merge.
Ordem combinada em 03/12/2026: infraestrutura mínima feita de uma vez, e o tempo vai para backend, IA e front-end.

## Fase 1 — Esqueleto
- [ ] FI-1 Esqueleto do projeto: uv, layout `src/`, Ruff, pytest, Alembic, Docker Compose com PostgreSQL + pgvector, `/health` com teste e CI

## Fase 2 — Backend (domínio da frota)
- [ ] Veículos (caminhão ou ônibus, placa, modelo, quilometragem, situação)
- [ ] Motoristas
- [ ] Viagens
- [ ] Abastecimentos e consumo médio
- [ ] Manutenções (preventiva, corretiva, próximas revisões)
- [ ] Dados simulados para popular o banco

## Fase 3 — IA
- [ ] Agente com tool calling consultando os dados da frota
- [ ] RAG com pgvector sobre manuais e procedimentos internos
- [ ] Human-in-the-loop: o agente propõe uma ação e o gestor aprova antes de gravar
- [ ] Avaliação das respostas (evals) e observabilidade

## Fase 4 — Front-end
- [ ] Tela de chat e painel em React

## Decisões tomadas
- 03/12/2026: pastas por domínio (`src/frota/vehicles/`, `drivers/`...), cada uma com models, schemas, regras e rotas. Mexer em manutenção = abrir uma pasta só.
- 03/12/2026: código em inglês (nomes de classes, funções, tabelas); comentários, documentação e mensagens ao usuário em português.
- 03/12/2026: uv no lugar de pip + requirements: um `pyproject.toml` para tudo e o `uv.lock` travando a versão de cada pacote.
- 03/12/2026: Alembic configurado no `pyproject.toml`, com a URL do banco vinda das configurações do projeto (sem `alembic.ini`).
- 03/12/2026: LLM Gemini (plano gratuito), como no SaudeVigia. Só dados simulados são enviados.
- 03/12/2026: o modelo de veículo cobre caminhão e ônibus (campo de tipo).
