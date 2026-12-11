# Roadmap — FrotaInteligente

Organização: Jira (espaço FI). Uma branch e um Pull Request por tarefa, com CI verde antes do merge.
Ordem combinada em 03/12/2026: infraestrutura mínima feita de uma vez; depois, **fatias verticais**: cada domínio da frota entra junto com a tool que o agente usa para consultá-lo.

## Fase 1 — Esqueleto
- [x] FI-1 Esqueleto do projeto: uv, layout `src/`, Ruff, pytest, Alembic, Docker Compose com PostgreSQL + pgvector, `/health` com teste e CI

## Fase 2 — Primeiro assistente
- [ ] FI-2 Veículos: model `Vehicle` (tipo caminhão ou ônibus, placa, modelo, ano, quilometragem, situação), primeira migration, schemas, repository, service e rota de consulta, com testes
- [ ] FI-3 Dados simulados de veículos: script de seed com 30–50 caminhões e ônibus (placas brasileiras, quilometragem e situações variadas)
- [ ] FI-4 Primeiro agente (LangGraph + Gemini) com uma tool que consulta veículos e rota `POST /perguntar`, com testes
- [ ] Deploy: API no Render + banco no Neon (pgvector ativado, migrations aplicadas), link no README

## Fase 3 — Crescer o assistente
- [ ] Abastecimentos: domínio (litros, valor em R$, km no abastecimento) + seed + tool de consumo médio e gasto por veículo
- [ ] Manutenções: domínio (preventiva e corretiva, custo, próximas revisões) + seed + tool de consulta
- [ ] Human-in-the-loop: o agente propõe agendar uma manutenção e o gestor aprova antes de gravar
- [ ] Motoristas e viagens: domínio + seed + tool (só o que as perguntas do assistente precisarem)

## Fase 4 — Conhecimento
- [ ] RAG com pgvector sobre manuais e procedimentos internos (documentos simulados)

## Fase 5 — Qualidade e front-end
- [ ] Avaliação das respostas (evals)
- [ ] Observabilidade (Langfuse)
- [ ] Front-end: projeto React (Vite + TypeScript) em `frontend/`, no Docker Compose e no CI
- [ ] Tela Visão geral: cartões (custo de manutenção no mês, custo por km, % de preventiva, veículos parados), situação da frota e top 5 veículos mais caros
- [ ] Tela Assistente: chat com o agente (`POST /perguntar`)
- [ ] Tela Aprovações: ações propostas pelo agente, com aprovar e recusar (human-in-the-loop)
- [ ] Tela Veículo: dados, abastecimentos, manutenções e alertas de um veículo
- [ ] Extra, se sobrar tempo: mapa da frota

## Decisões tomadas
- 03/12/2026: pastas por domínio (`src/frota/vehicles/`, `drivers/`...), cada uma com models, schemas, regras e rotas. Mexer em manutenção = abrir uma pasta só.
- 03/12/2026: código em inglês (nomes de classes, funções, tabelas); comentários, documentação e mensagens ao usuário em português.
- 03/12/2026: uv no lugar de pip + requirements: um `pyproject.toml` para tudo e o `uv.lock` travando a versão de cada pacote.
- 03/12/2026: Alembic configurado no `pyproject.toml`, com a URL do banco vinda das configurações do projeto (sem `alembic.ini`).
- 03/12/2026: LLM Gemini (plano gratuito), como no SaudeVigia. Só dados simulados são enviados.
- 03/12/2026: o modelo de veículo cobre caminhão e ônibus (campo de tipo).
- 03/12/2026: fatias verticais em vez de "backend completo e depois IA". A tool do agente chama o service do domínio, então cada domínio só é construído quando o agente precisa dele. Assim a IA aparece cedo e as consultas são desenhadas para as perguntas reais, sem refazer rotas depois.
- 03/12/2026: o banco só recebe gravações pelo fluxo de aprovação (human-in-the-loop). Não há rotas `POST`/`PUT` de cadastro "porque sim"; os dados vêm do seed.
- 03/12/2026: front-end enxuto com 4 telas (Visão geral, Assistente, Aprovações, Veículo), em português, R$ e km. Os números da Visão geral saem dos mesmos services das tools do agente. Mapa ao vivo fica como extra: dá muito trabalho e não mostra IA.
- 03/12/2026: um banco por ambiente. Desenvolvimento, testes e CI usam o PostgreSQL do Docker (rápido, pode apagar e recriar); o site publicado usa o Neon. O código não muda: só a `DATABASE_URL` do ambiente.
