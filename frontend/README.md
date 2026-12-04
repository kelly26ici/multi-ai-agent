# Multi AI Agent Chat UI

This frontend adapts the open-source [LangChain Agent Chat UI](https://github.com/langchain-ai/agent-chat-ui) for this repository's Python LangGraph supervisor.

## Start

From the repository root, start the graph server:

```bash
uv sync --extra dev
uv run langgraph dev --no-browser
```

Then, from this directory:

```bash
cp .env.example .env.local
corepack enable
pnpm install
pnpm dev
```

Visit http://localhost:3000. The default configuration connects to the `agent` graph on http://127.0.0.1:2024.

The frontend retains Agent Chat UI features including streamed messages, thread history, tool calls, uploads, and interrupt review controls. The Python backend and provider credentials remain server-side.

## Production

The LangGraph development server is for local development and testing. Before production, deploy the graph with persistent storage and configure authentication. Do not expose the bundled API passthrough with a LangSmith API key unless requests to that route are authenticated and authorized.

The upstream Agent Chat UI source is MIT-licensed; its license is included in this directory.
