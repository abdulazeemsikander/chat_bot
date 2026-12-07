# AI Engineering Lab

A collection of small AI engineering projects. The current project is **Awara Chatbot**, a command-line assistant that uses Groq's OpenAI-compatible API.

## Awara Chatbot

The chatbot keeps the conversation in memory for the current run, limits each user message to 10 tokens, and ends the session when the conversation token count is over 300. It prints the conversation and token usage when you exit.

### Requirements

- Python 3.14 (as specified in the Pipfile)
- A Groq API key
- Pipenv

### Setup

1. Install [Pipenv](https://pipenv.pypa.io/en/latest/).
2. From the repository root, install the project dependencies:

   ```bash
   pipenv install
   ```

3. Create a `.env` file in the repository root and add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

   Keep this key private. `.env` is ignored by Git; do not commit credentials.

### Run

From the repository root:

```bash
pipenv run python 01-chatbot/chat_bot.py
```

Ask a question when prompted. Enter `q`, `quit`, `exit`, `bye`, or `see you` to end the chat.

The first run downloads the `meta-llama/Meta-Llama-3-8B` tokenizer used to count input tokens. The chatbot sends requests to Groq using the `openai/gpt-oss-120b` model.

### Notes

- The token limit is based on the tokenizer and API usage reported by the selected models; the local input count is an estimate.
- The displayed cost is an estimate calculated from rates hard-coded in the script. It may not match current provider pricing.
- Conversation history is kept in memory and printed by the report at the end of the session.
