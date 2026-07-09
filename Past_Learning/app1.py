#Adding content as user message

from ollama import chat

user_message = input("You: ")

response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": user_message
        }
    ]
)

print("\nAI:")
print(response.message.content)