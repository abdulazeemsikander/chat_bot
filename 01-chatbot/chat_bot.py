from email.mime import message

import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer
import time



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

        self.iteration = 0

    def trim_messages(self, max_number=4):
        if len(self.messages) < max_number:
            return

        system_messages =[m for m in self.messages if m['role'] == 'system']
        other_messages =[m for m in self.messages if m['role'] != 'system']

        trimmed_messages = other_messages[-max_number:]

        self.messages = [*system_messages, *trimmed_messages]

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return 

        system_messages =[m for m in self.messages if m['role'] == 'system']
        other_messages =[m for m in self.messages if m['role'] != 'system']

        early_messages, last_messages = other_messages[0:5], other_messages[5:]
        
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=[{
                'role': 'system',
                'content': 'Summarize the messages concisely, keeping key facts and decisions.'
            }, *early_messages]
        )

        summarized_message = {
             'role': 'system',
             'content': f'''This is a summary of five early messages: {response.choices[0].message.content}'''
        }

        self.messages = [*system_messages, summarized_message, *last_messages]
        print('Summarization was Successful.')
    
    def bot(self, message):
        self.messages.append({'role': 'user', 'content': message})
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=self.messages,
            stream=True
        )

        response_text= ""

        for chunk in response:
            if chunk.choices:
                choice = chunk.choices[0]
                content = choice.delta.content
                if content:
                    print(content, end='', flush=True)
                    response_text += content
                    time.sleep(0.05)   

            if chunk.usage is not None:
                self.total_tokens += chunk.usage.total_tokens
                self.input_tokens += chunk.usage.prompt_tokens
                self.output_tokens += chunk.usage.completion_tokens

        print()
        
        self.messages.append({'role': 'assistant', 'content': response_text})

    
        self.summarize_messages()

        return response_text

    

    def chat(self):
        encoding = AutoTokenizer.from_pretrained('meta-llama/Meta-Llama-3-8B')
        while True:
            self.iteration += 1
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

            if(self.total_tokens > 10000):  #Adding limit to the number of tokens in the conversation history
                print(f"Unfortunately, the total tokens consumed: {self.total_tokens}. This exceeds the limit of 300 tokens. Please start a new conversation.")
                break

            self.bot(user_input)
            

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