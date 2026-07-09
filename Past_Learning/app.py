# This is a simple example of using the Ollama Python SDK to interact with a large language model (LLM). The code sends a message asking "What is an LLM?" to the specified model and prints the response.
from ollama import chat

response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is an LLM?"
        }
    ]
)

print(response.message.content)