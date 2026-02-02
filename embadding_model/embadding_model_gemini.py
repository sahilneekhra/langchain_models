from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", dimensions=32)

document = [
    "Delhi is the capital of India", 
    "Mumbai is the financial capital of India", 
    "Bangalore is the IT capital of India"
]

result = model.embed_documents(document)

print(str(result))

