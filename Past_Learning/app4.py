#Adding streaming
from ollama import chat

print("=" * 40)
print("      AI Learning Chatbot")
print("=" * 40)
print("Type 'exit' to quit.\n")

messages = [
    {
        "role": "system",
        "content": """
You are an expert DevOps trainer.

Explain concepts clearly.

Use simple English.

Whenever possible:

- Give examples.
- Give Linux commands.
- Explain step by step.
- If the question is about Kubernetes, Docker, Azure or GitHub, answer like a senior DevOps engineer teaching a beginner.

Keep answers friendly.
"""
    }
]

while True:

    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("\nGoodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    stream = chat(
        model="qwen2.5:3b",
        messages=messages,
        stream=True
    )

    print("\n🤖 AI: ", end="")

    assistant_message = ""

    for chunk in stream:
        content = chunk.message.content
        print(content, end="", flush=True)
        assistant_message += content

    print()

    print("\n" + "=" * 50)
    print("🤖 AI Assistant")
    print("=" * 50)
    print(assistant_message)
    print("=" * 50)

    messages.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )