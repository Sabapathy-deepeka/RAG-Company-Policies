from openai import OpenAI
from dotenv import load_dotenv
import os
from typing import List

load_dotenv(override=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

ENCODING_MODEL = "text-embedding-3-small" 

def embedder_text(chunks: List[str]) -> List[List[float]]:
    embeddings = []
    for chunk in chunks:
        response = client.embeddings.create(
            input=chunk,
            model=ENCODING_MODEL
        )
        embeddings.append(response.data[0].embedding)
        print(f"Generated embedding for chunk", embeddings[0])
    return embeddings

def embed_user_query(query: str) -> List[float]:
    response = client.embeddings.create(
        input=query,
        model=ENCODING_MODEL
    )
    print(f"Generated embedding for user query")
    return response.data[0].embedding