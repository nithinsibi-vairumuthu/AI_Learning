#adding professional layer with user exit option and system message
from ollama import chat

print("=" * 40)
print("      AI Learning Chatbot")
print("=" * 40)
print("Type 'exit' to quit.\n")

while True:

    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("\nGoodbye!")
        break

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
    print()