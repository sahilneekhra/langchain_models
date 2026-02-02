from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()

from langchain_google_genai import GoogleGenerativeAIEmbeddings

gemini_emb = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", dimensions=300)

question = "who is Sahil?"
documents = [
    "Delhi is the capital of India", 
    "Mumbai is the financial capital of India", 
    "Bangalore is the IT capital of India",
    "Sahil's last name is Neekhra"
]

gemini_doc_embedding = gemini_emb.embed_documents(documents)

gemini_question_embadding = gemini_emb.embed_query(question)

cosine_sim_score = cosine_similarity([gemini_question_embadding], gemini_doc_embedding)[0]

enumarated_score = list(enumerate(cosine_sim_score))

sorted_result = sorted(enumarated_score, key=lambda x:x[1], reverse = True)

print(documents[sorted_result[0][0]])




