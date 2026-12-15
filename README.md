# Ollama Agent BRE

Agente simples em LangGraph que conversa com um modelo local rodando no [Ollama](https://ollama.com). Projeto de estudo, criado a partir de exercícios de LangChain e LangGraph.

## Estrutura

```
.
├── src/
│   └── ollama_agent_bre/
│       ├── __init__.py
│       ├── __main__.py        # Permite `python -m ollama_agent_bre`
│       ├── main.py            # Ponto de entrada: função main(), lê a pergunta e imprime o histórico
│       ├── graph.py           # build_graph(): monta e compila o grafo
│       └── utils/
│           └── models.py      # State (estado do grafo) e o nó `model` (chamada ao Ollama)
├── pyproject.toml             # Dependências e o script `ollama-agent`
├── uv.lock
└── .python-version            # 3.15
```

## Como funciona

O agente é um grafo com um único nó:

```
START → model → END
```

- **`State`** (`utils/models.py`): um `TypedDict` com o campo `messages`, uma lista de dicionários. O campo usa `operator.add` como reducer, então cada nó que devolve `messages` acrescenta ao histórico em vez de substituí-lo.
- **`model`** (`utils/models.py`): recebe o estado, põe o `SYSTEM_PROMPT` no início do histórico, chama `chat()` do Ollama com o modelo `llama3.2:3b` e devolve a resposta como nova mensagem.
- **`build_graph`** (`graph.py`): cria o `StateGraph`, adiciona o nó `model`, liga `START → model → END` e compila o grafo.
- **`main`** (`main.py`): constrói o grafo, lê uma pergunta do terminal, executa o agente e imprime todas as mensagens do histórico.

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/)
- Python 3.15 (o `uv` instala se não encontrar)
- Ollama instalado e rodando, com o modelo baixado:

```bash
ollama pull llama3.2:3b
ollama serve   # se o servidor ainda não estiver ativo
```

## Como rodar

Na raiz do projeto:

```bash
uv sync
uv run ollama-agent
```

Alternativas equivalentes:

```bash
uv run python -m ollama_agent_bre
```

## Trocando o modelo ou o provedor

Em `utils/models.py`, o modelo padrão é `MODEL = "llama3.2:3b"`. Há outras opções comentadas no mesmo arquivo: `qwen3.5:4b`, e blocos para OpenAI, Anthropic, Azure OpenAI, AWS Bedrock e Google Vertex AI, que usam `init_chat_model` ou clientes específicos. Para usar um deles, comente o bloco ativo e descomente o desejado. Os blocos de Azure, Bedrock e Vertex precisam das variáveis de ambiente indicadas em comentário.

## Limitações conhecidas

- **Versão fixada do cliente Ollama.** O `pyproject.toml` fixa `ollama==0.1.0`. O código aceita tanto a resposta em dicionário quanto em objeto, mas vale confirmar a versão instalada com `uv pip show ollama`.
- **Sem memória entre execuções.** Cada execução começa com o histórico vazio; nada é persistido.
- **Um nó só.** O grafo serve de base para estudar LangGraph, mas ainda não usa tools nem ramificações.
