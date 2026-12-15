"""Constrói o grafo do agente."""

from langgraph.graph import END, START, StateGraph

from ollama_agent_bre.utils.models import State, model


def build_graph():
    builder = StateGraph(State)
    builder.add_node("model", model)
    builder.add_edge(START, "model")
    builder.add_edge("model", END)
    return builder.compile()
