from email.mime import message

import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)

messages=[
{'role': 'user', 
 'content': '''You are a helpful Assistant. Your name is Awara Chatbot. 
            Introduce yourself in the first message. 
            Give short and helpful answers.'''}
]

def bot(message):
    messages.append({'role': 'user', 'content': message})
    response = llm.chat.completions.create(
        model='openai/gpt-oss-120b',
        messages=messages
    )
    response_text = response.choices[0].message.content
    messages.append({'role': 'assistant', 'content': response_text})   #storing history
    return response_text

EXIT_WORDS = {"q", "quit", "exit", "bye", "see you"}

def chat():
    while True:
        print("\n")
        user_input = input("Ask something (type 'q' to terminate): ")
        command = user_input.strip().lower()
        print("\n")
        if command in EXIT_WORDS:
            print("Terminating the chatbot. Goodbye!")
            break
        bot_answer = bot(user_input)
        print(bot_answer)


def main():
 chat()

if __name__=='__main__':
    main()