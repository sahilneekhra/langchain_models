from google import genai
from dotenv import load_dotenv


import os, ssl, sys
from email.message import EmailMessage
from dotenv import load_dotenv
from google import genai
from google.genai import types
from websockets import client

load_dotenv()
# The client gets the API key from the environment variable `GEMINI_API_KEY`./

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents="Explain how AI works in a few words",
    # config=types.GenerateContentConfig(
    #     thinking_config=types.ThinkingConfig(thinking_budget=0) # Disables thinking
    # )
)
print(response.text)