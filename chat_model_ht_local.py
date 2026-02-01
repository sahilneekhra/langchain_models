from dotenv import load_dotenv
import os
load_dotenv()
os.environ["HF_HOME"] = "C:/GitRepo/HuggingFace_cache"
os.environ["HF_HUB_CACHE"] = "C:/GitRepo/HuggingFace_cache/hub"

# keep these two commented for first run when wanna download model in local, after that, use it anytime without internet using below two variables

# os.environ["TRANSFORMERS_OFFLINE"] = "1"
# os.environ["HF_DATASETS_OFFLINE"] = "1"


from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 100, "temperature": 0.5 }
    )

model = ChatHuggingFace(llm = llm)

result = model.invoke("what is the capital of india?")

print(result.content)

