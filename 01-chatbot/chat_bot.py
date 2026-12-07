from email.mime import message

import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer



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

total_tokens = 0

EXIT_WORDS = {"q", "quit", "exit", "bye", "see you"}


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages=[
        {'role': 'user', 
        'content': '''You are a helpful Assistant. Your name is Awara Chatbot. 
        Introduce yourself in the first message. 
        Give short and helpful answers.'''}
        ]       

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
    
    def bot(self, message):

        self.messages.append({'role': 'user', 'content': message})
        
#        response = self.llm.chat.completions.create(
#            model='openai/gpt-oss-120b',
#            messages=self.messages
#            stream=True
#        )
#        response_text = response.choices[0].message.content
#        self.messages.append({'role': 'assistant', 'content': response_text})
#        self.total_tokens += response.usage.total_tokens   #storing history
#        self.input_tokens += response.usage.prompt_tokens   #storing history
#        self.output_tokens += response.usage.completion_tokens   #storing history
       
        return response_text

    

    def chat(self):
        encoding = AutoTokenizer.from_pretrained('meta-llama/Meta-Llama-3-8B')
        while True:
            print("\n")
            user_input = input("Ask something (type 'q' to terminate): ")
            command = user_input.strip().lower()
            print("\n")
            if command in EXIT_WORDS:
                print("Terminating the chatbot. Goodbye!")
                break
            token_count = len(encoding.encode(user_input))
            if(token_count > 10):  #Adding limit to the number of tokens in the input message
                print(f"Your input has {token_count} tokens, which exceeds the limit of 10 tokens. Please enter a shorter message.")
                continue

            if(self.total_tokens > 300):  #Adding limit to the number of tokens in the conversation history
                print(f"Unfortunately, the total tokens consumed: {self.total_tokens}. This exceeds the limit of 300 tokens. Please start a new conversation.")
                break

            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):
        for message in self.messages:
            print(message)
        print(f"\nConsumed Tokens: {self.total_tokens}")
        print(f"Estimated Cost: ${(self.input_tokens * 0.05 + self.output_tokens * 0.08) / 1_000_000:.6f}")


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()

if __name__=='__main__':
    main()