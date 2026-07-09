from ollama import chat

# ----------------------------
# Read document
# ----------------------------
with open("documents/F1.txt", "r") as file:
    document = file.read()

# ----------------------------
# Welcome Screen
# ----------------------------
print("=" * 50)
print("        AI Learning Chatbot")
print("=" * 50)
print("Type 'exit' to quit.\n")

# ----------------------------
# Conversation History
# ----------------------------
messages = [
    {
        "role": "system",
        "content": f"""
You are an expert DevOps trainer.

Explain concepts clearly.

Use simple English.

Whenever possible:

- Give examples.
- Give Linux commands.
- Explain step by step.
- If the question is about Kubernetes, Docker, Azure or GitHub, answer like a senior DevOps engineer teaching a beginner.

IMPORTANT:
Use the following notes whenever they are relevant.
If the answer exists in these notes, prefer these notes over your own knowledge.

-------------------------
{document}
-------------------------
"""
    }
]

# ----------------------------
# Chat Loop
# ----------------------------
while True:

    # Get User Input
    user_message = input("You: ")

    # Exit Condition
    if user_message.lower() == "exit":
        print("\n👋 Goodbye!")
        break

    # Add User Message
    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    # Stream Response
    stream = chat(
        model="qwen2.5:3b",
        messages=messages,
        stream=True
    )

    print("\n🤖 AI: ", end="")

    assistant_message = ""

    for chunk in stream:
        content = chunk.message.content or ""
        print(content, end="", flush=True)
        assistant_message += content

    print("\n")

    # Save Assistant Response
    messages.append(
        {
            "role": "assistant",
            "content": assistant_message
        }
    )