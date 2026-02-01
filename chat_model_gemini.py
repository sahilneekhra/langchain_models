from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=os.getenv("GEMINI_API_KEY"), temperature=0.5)

''' Here we just had to give the query and the model will return the answer  in content'''
result = model.invoke("what is the capital of india?")

print(result.content)