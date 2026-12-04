# Multi AI Agent

An e-mail assistant built with LangChain and LangGraph: notebook-style lessons, a
supervisor agent that delegates to research and writing subagents, and tools that
send real Gmail and Google Calendar actions.

## Layout

```
src/agents_from_scratch/
├── agents/              # supervisor, researcher, email writer
├── app/                 # Chainlit chat UI
├── config/              # settings, prompts, tool prompt templates
├── core/                # shared httpx client, Google OAuth, loguru setup
├── data/urls.py         # docs links the lessons point to
├── tools/               # email, calendar, search, and crawl tools
├── server.py            # LangGraph Agent Server graph export
└── main.py

frontend/                # Next.js Agent Chat UI
lessons/                 # notebook-style lessons: 01_models ... 08_evaluation
tests/                   # schema tests and lesson smoke tests
```

## Quickstart

```bash
uv sync --extra dev
cp .env.example .env
python lessons/01_models.py
```

## Agent Chat UI

The repository includes the [LangChain Agent Chat UI](https://github.com/langchain-ai/agent-chat-ui)
as a Next.js frontend in `frontend/`. It connects to the existing supervisor graph
through the LangGraph Agent Server. The original Chainlit interface remains available.

### Run locally

Start the graph API from the repository root:

```bash
uv run langgraph dev --no-browser
```

In a second terminal, start the frontend:

```bash
cd frontend
cp .env.example .env.local
corepack enable
pnpm install
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000). The frontend is preconfigured to
connect to the `agent` graph at `http://127.0.0.1:2024`.

The Agent Chat UI provides streaming responses, thread history, tool-call visibility,
file uploads, and LangGraph interrupt handling for the email writer's approval step.
The local Agent Server is intended for development; configure persistent storage and
authentication before exposing a production deployment.

### Chainlit interface

The existing Chainlit chat UI is still available:

```bash
chainlit run src/agents_from_scratch/app/chainlit.py -w
```

## Configuration

`.env` is nested by provider with `__` as the delimiter:

| Key | What for |
| --- | --- |
| `NVIDIA__API_KEY` | model provider key |
| `NVIDIA__MODELS__SUPERVISOR_MODEL` | model for the supervisor agent |
| `NVIDIA__MODELS__RESEARCHER_MODEL` | model for the researcher subagent |
| `NVIDIA__MODELS__EMAIL_WRITER_MODEL` | model for the email writer subagent |
| `NVIDIA__TEMPERATURE__*` | per-agent sampling temperature |
| `LANGSMITH_TRACING`, `LANGSMITH_API_KEY`, `LANGSMITH_PROJECT` | tracing and evaluation |
| `TAVILY_API_KEY`, `EXA_API_KEY`, `KEENABLE_API_KEY`, ... | search provider keys |

Every provider in `settings.py` takes the same block: `api_key`, `models`, and
`temperature`.

## Search tools

Providers with an official LangChain integration use it: `TavilySearch`,
`ExaSearchResults`, `KeenableSearch`, `DiffbotWebSearchTool`, `LinkupSearchTool`,
`FirecrawlSearch`, `FirecrawlCrawl`. The rest call their REST API over the shared
httpx client from `core/clients.py`. A provider without a key is skipped with a
loguru warning.

## Gmail and Calendar

The tools send real e-mail and create real events. OAuth consent runs on first use
and the token is stored in `.secrets/token.json`; drop the downloaded OAuth client
JSON as `.secrets/credentials.json` before that. `.secrets/` and `.env` are
git-ignored.
