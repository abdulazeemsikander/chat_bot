import os

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("Set GROQ_API_KEY in the environment or in a .env file.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1",
)

SYSTEM_PROMPT = (
    "You are a helpful assistant named Awara Chatbot. "
    "Introduce yourself in the first message and give short, helpful answers."
)
MODEL = "openai/gpt-oss-120b"
MAX_MESSAGE_LENGTH = 500
MAX_HISTORY_MESSAGES = 12


def respond(message: str, history: list[dict[str, str]]) -> str:
    if len(message) > MAX_MESSAGE_LENGTH:
        raise gr.Error(f"Please keep messages to {MAX_MESSAGE_LENGTH} characters or fewer.")

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for item in history[-MAX_HISTORY_MESSAGES:]:
        if item.get("role") in {"user", "assistant"} and isinstance(item.get("content"), str):
            messages.append({"role": item["role"], "content": item["content"]})
    messages.append({"role": "user", "content": message})

    try:
        response = client.chat.completions.create(model=MODEL, messages=messages)
    except OpenAIError as error:
        raise gr.Error(f"The Groq request failed: {error}") from error

    return response.choices[0].message.content or ""


demo = gr.ChatInterface(
    fn=respond,
    title="Awara Chatbot",
    description="A conversational assistant powered by Groq.",
    chatbot=gr.Chatbot(height=450),
    textbox=gr.Textbox(
        placeholder="Ask Awara Chatbot a question...",
        max_length=MAX_MESSAGE_LENGTH,
    ),
)
demo.queue(default_concurrency_limit=1)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
    )
