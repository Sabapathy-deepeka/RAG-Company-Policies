from embedder import embed_user_query
from vectorStore import search_vector_data
from llmResponse import generate_llm_response
from typing import List

def process_user_query(query: str):
    embedding = embed_user_query(query)
    matched_chunks = search_vector_data(embedding)
    model_response = generate_llm_response(query, "\n\n".join(matched_chunks))
    print("Model Response:\n", model_response)

if __name__ == "__main__":
    user_query = "What is the deadline to enroll on benefits for new hires?, Also tell me about the employer match details for 401K?"
    process_user_query(user_query)