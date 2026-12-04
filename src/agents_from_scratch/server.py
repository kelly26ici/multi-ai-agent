"""Graph export for the LangGraph Agent Server."""

from agents_from_scratch.agents.supervisor import build_agent

# Agent Server supplies persistence; do not attach Chainlit's InMemorySaver.
graph = build_agent()
