import os                       # lets us read environment variables
from dotenv import load_dotenv  # reads .env into environment variables
from groq import Groq           # Groq's official client

load_dotenv()  # finds .env and loads it (won't overwrite variables that already exist)

client = Groq(api_key=os.environ["GROQ_API_KEY"])  # authenticate with your key

response = client.chat.completions.create(
    model=os.environ["GROQ_MODEL"],                   # which LLM to use
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)

print(response.choices[0].message.content)  # the model's reply text
print(response.usage)                       # tokens used (you'll learn this tomorrow)