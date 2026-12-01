import json
from urllib.request import Request, urlopen


class VoiceAssistant:
    def __init__(self, model="qwen2.5:1.5b"):
        self.model = model
        self.history = []

    def respond(self, text):
        if not text.strip():
            raise ValueError("Text cannot be empty")

        messages = [
            {
                "role": "system",
                "content": "You are a voice assistant. Give concise, natural spoken answers."
            }
        ]

        messages.extend(self.history)

        messages.append({
            "role": "user",
            "content": text
        })

        request = Request(
            "http://127.0.0.1:11434/api/chat",
            data=json.dumps({
                "model": self.model,
                "messages": messages,
                "stream": False
            }).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request, timeout=180) as response:
            answer = json.loads(
                response.read()
            )["message"]["content"]

        self.history.extend([
            {"role": "user", "content": text},
            {"role": "assistant", "content": answer}
        ])

        self.history = self.history[-20:]

        return answer

    def reset(self):
        self.history.clear()
