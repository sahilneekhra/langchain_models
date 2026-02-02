from dotenv import load_dotenv
import os
load_dotenv()
os.environ["HF_HOME"] = "C:/GitRepo/HuggingFace_cache"
os.environ["HF_HUB_CACHE"] = "C:/GitRepo/HuggingFace_cache/hub"

from langchain_huggingface import HuggingFaceEmbeddings


emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text = "Hello, how are you?"

result = emb.embed_query(text)

print(str(result))
