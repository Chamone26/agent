"""Ponto de entrada do agente: `uv run ollama-agent`."""

from ollama_agent_bre.graph import build_graph


def main() -> None:
    agent = build_graph()
    pergunta = input("Você: ")
    response = agent.invoke({"messages": [{"role": "user", "content": pergunta}]})
    for m in response["messages"]:
        print(f"{m['role']}: {m['content']}")
