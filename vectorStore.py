from pinecone import Pinecone
import os
from typing import List
from dotenv import load_dotenv

load_dotenv()

pinecone_client = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pinecone_client.Index(os.getenv("PINECONE_INDEX_NAME"))

def vector_data(chunks: List[str], embeddings: List[List[float]], namespace: str = ""):
    vectors_to_upsert = []
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        vector_data = {
            "id": f"chunk-{i}",
            "values": embedding,
            "metadata": {
                "text": chunk,
                "chunk_index": i
                }
        }
        vectors_to_upsert.append(vector_data)

        #Upsert vectors in batches of 100
        batch_size = 100
        for i in range(0, len(vectors_to_upsert), batch_size):
            batch = vectors_to_upsert[i:i + batch_size]
            index.upsert(vectors=batch, namespace=namespace)
            print(f"Upserted batch of {len(batch)} vectors to Pinecone index.")

def search_vector_data(query_embedding: List[float], top_k: int = 5, namespace: str = ""):
    response = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True,
        namespace=namespace
    )
    print(f"Retrieved {len(response.matches)} matches from Pinecone index.")
    chunks_matched = []
    for match in response.matches:
        chunks_matched.append(match.metadata.get("text",""))   
    return chunks_matched