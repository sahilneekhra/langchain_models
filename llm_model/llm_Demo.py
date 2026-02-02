from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-2.5-flash", api_key=os.getenv("GEMINI_API_KEY"))


''' Here we just had to give the query and the model will return the answer '''
result = llm.invoke("what is the capital of india?")

print(result)


