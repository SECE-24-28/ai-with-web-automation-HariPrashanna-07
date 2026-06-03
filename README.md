# Llama 3 Chatbot using Python and Ollama

A simple AI chatbot built with Python, Ollama, and Llama 3. The chatbot runs locally on your machine, maintains conversation history, and provides real-time responses through a command-line interface.

---

## Features

- 🤖 Powered by Llama 3
- 💬 Conversational memory
- ⚡ Fast local inference
- 🔒 Runs completely offline after model download
- 🖥️ Simple command-line interface
- 🔄 Streaming response support
- 📦 Easy setup and deployment

---

## Project Structure

```text
llama3-chatbot/
│
├── chatbot.py
├── requirements.txt
└── README.md
```

---

## Prerequisites

Before running this project, ensure you have:

- Python 3.8 or higher
- Ollama installed
- At least 8 GB RAM recommended
- Internet connection for the initial model download

---

## Installing Ollama

### Windows

1. Visit the official Ollama website:
   https://ollama.com

2. Download and install Ollama.

3. Verify installation:

```bash
ollama --version
```

### Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify installation:

```bash
ollama --version
```

### macOS

Download from:

```text
https://ollama.com/download
```

Verify installation:

```bash
ollama --version
```

---

## Download Llama 3 Model

Pull the model using:

```bash
ollama pull llama3
```

For a larger and more capable model:

```bash
ollama pull llama3:70b
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

Create a file named `requirements.txt`

```text
ollama
```

Install:

```bash
pip install -r requirements.txt
```

---

## Chatbot Source Code

Create `chatbot.py`

```python
import ollama

print("===================================")
print("      Llama 3 AI Chatbot")
print("===================================")
print("Type 'exit' to quit.\n")

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("\nBot: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    bot_reply = response["message"]["content"]

    print("\nBot:", bot_reply)
    print()

    messages.append({
        "role": "assistant",
        "content": bot_reply
    })
```

---

## Running the Chatbot

Start Ollama:

```bash
ollama serve
```

Run the chatbot:

```bash
python chatbot.py
```

---

## Example

```text
===================================
      Llama 3 AI Chatbot
===================================

Type 'exit' to quit.

You: Hello

Bot: Hello! How can I assist you today?

You: What is Python?

Bot: Python is a high-level programming language known for its simplicity and readability.
```

---

## Streaming Version

For real-time token generation:

```python
import ollama

messages = []

print("Llama 3 Streaming Chatbot")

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
```

---

## Troubleshooting

### Model Not Found

Error:

```text
pull model manifest: file does not exist
```

Solution:

```bash
ollama pull llama3
```

### Ollama Not Running

Error:

```text
Connection refused
```

Solution:

```bash
ollama serve
```

### Python Module Not Found

Error:

```text
ModuleNotFoundError: No module named 'ollama'
```

Solution:

```bash
pip install ollama
```

---

## Future Improvements

- Web-based interface using Flask
- Streamlit UI
- Voice input/output
- PDF document chat
- Retrieval-Augmented Generation (RAG)
- Multi-user support
- Chat history database
- Custom fine-tuned models
- Docker deployment

---

## Technologies Used

- Python
- Ollama
- Llama 3
- Virtual Environment (venv)

---

## License

This project is released under the MIT License.

---

## Author

Developed as a local AI chatbot project using Llama 3 and Python.

⭐ Feel free to fork, modify, and improve the project.
