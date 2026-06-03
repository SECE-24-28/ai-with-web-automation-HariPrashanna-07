import ollama

messages = []

print("Llama3 Streaming Chatbot")
print("Type 'exit' to quit.\n")

while True:
    prompt = input("You: ")

    if prompt.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": prompt
    })

    stream = ollama.chat(
        model="llama3",
        messages=messages,
        stream=True
    )

    print("Bot: ", end="")

    full_response = ""

    for chunk in stream:
        content = chunk["message"]["content"]
        print(content, end="", flush=True)
        full_response += content

    print("\n")

    messages.append({
        "role": "assistant",
        "content": full_response
    })
