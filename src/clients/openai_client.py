from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
client = OpenAI()  # Initialize the OpenAI client


response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages= [
        {
            "role": "user",
            "content": "O que é engenahria de contetxo?"
        }
    ],
    stream=True,
    stream_options={"include_usage": True}
)

usage = None  # Initialize usage variable
full_response = ""  # Initialize a variable to store the full response
for chunk in response:
    if chunk.choices:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)
            full_response += content  # Append the content to the full responses

    if chunk.usage is not None:
        usage = chunk.usage  # Update usage with the latest chunk's usage



if usage is not None:
    print("\n---------------------------------")
    print(f"Tokens de entrada: {usage.prompt_tokens}")
    print(f"Tokens de saída: {usage.completion_tokens}")
    print(f"Total de tokens: {usage.total_tokens}")