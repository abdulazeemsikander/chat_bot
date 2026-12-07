# 🤖 Awara Chatbot

A simple command-line AI assistant powered by Groq. Awara Chatbot keeps conversation context during a session and reports token usage when you leave.

---

## ✨ Features

- Interactive chat with conversational context
- Groq API integration using the OpenAI-compatible client
- Input limit of 10 tokenizer-counted tokens per message
- Stops accepting new messages after conversation usage exceeds 300 tokens
- End-of-session conversation, token usage, and estimated cost report

---

## 🚀 Getting Started

### Prerequisites

- Python 3.14 (the version specified in the Pipfile)
- [Pipenv](https://pipenv.pypa.io/en/latest/)
- A [Groq API key](https://console.groq.com/keys)

### Installation

From the repository root, install the dependencies:

```bash
pipenv install
```

Create a `.env` file in the repository root and set your API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. The `.env` file is ignored by Git; do not commit credentials.

### Start the chatbot

```bash
pipenv run python 01-chatbot/chat_bot.py
```

Ask a question when prompted. Enter `q`, `quit`, `exit`, `bye`, or `see you` to end the session.

---

## 📝 Usage Notes

- The first run downloads the `meta-llama/Meta-Llama-3-8B` tokenizer for counting input tokens.
- Chat requests use Groq's `openai/gpt-oss-120b` model.
- The 300-token conversation limit is checked before each request, so the final response may take the reported total over the limit.
- The cost shown is an estimate based on rates hard-coded in the script and may differ from current provider pricing.
- Conversation history is kept in memory for the session and printed in the final report.

---
