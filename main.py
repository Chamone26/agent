import requests

question = input("question: ")
print(question)

body = {
    "model": "qwen3.5:4b",
    "stream": False,
    "think": False,
    "messages": [
        {"role": "user", "content": question}
    ],
}

resposta = requests.post("http://localhost:11434/api/chat", json=body)
print(resposta.json()["message"])
