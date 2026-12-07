# 🤖 Awara Chatbot

A conversational assistant powered by Groq. Try it from the command line locally or launch the browser interface as a Hugging Face Space.

## 👀 Demo Preview

![Animated preview of the Awara Chatbot interface](assets/awara-chatbot-demo.gif)

*This is a mocked UI preview with an illustrative response; it makes no live API requests.*

---

## ✨ Features

- Interactive chat with conversational context
- Groq API integration using the OpenAI-compatible client
- Input limit of 10 tokenizer-counted tokens per message
- Stops accepting new messages after conversation usage exceeds 300 tokens
- End-of-session conversation, token usage, and estimated cost report
- Gradio browser interface with a 500-character message limit and bounded history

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

### Run the web interface locally

With the dependencies installed and `GROQ_API_KEY` set in `.env`, run:

```bash
pipenv run python app.py
```

Open the local URL printed by Gradio (typically `http://127.0.0.1:7860`).

### Host a public demo on Hugging Face Spaces

**Hosting note:** Hugging Face currently requires a Pro subscription to run a Gradio Space on the `cpu-basic` hardware. Check the current plan and pricing before creating the Space.

1. Create a new [Hugging Face Space](https://huggingface.co/new-space) and select **Gradio** as its SDK.
2. Add `app.py` and `requirements.txt` from this repository to the Space. Keep the Space's generated README metadata file.
3. In the Space's **Settings → Variables and secrets**, add `GROQ_API_KEY` as a **secret**.
4. Wait for the Space to build, then share its public URL.

The API key is read by the server and is not included in the browser. A public Space lets visitors send requests using your Groq account, so monitor usage and revoke the Space secret if you stop hosting the demo.

---

## 📝 Usage Notes

- The first run downloads the `meta-llama/Meta-Llama-3-8B` tokenizer for counting input tokens.
- Chat requests use Groq's `openai/gpt-oss-120b` model.
- The 300-token conversation limit is checked before each request, so the final response may take the reported total over the limit.
- The cost shown is an estimate based on rates hard-coded in the script and may differ from current provider pricing.
- Conversation history is kept in memory for the session and printed in the final report.
- The web interface is a separate browser entry point; it limits each message to 500 characters and sends only the latest 12 history messages to Groq.

---
