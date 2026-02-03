from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_llm_response(query: str, context:str):
    system_context =f"""You are a helpful assistant for answering user queriesbased on provided context.
    Use the context to provide accurate and concise answers. Do not make assumptions beyond the given context.
    If the context does not contain the answer, respond with "I don't know"."""

    response = client.chat.completions.create(
        model = "gpt-4o",
        messages = [
            {"role": "system", "content": system_context},
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {query}"}
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content