from groq import Groq
from dotenv import load_dotenv
import os                           #Used to read environment variables

load_dotenv()

def get_client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_answer(question, context):              #This function takes two inputs

    client = get_client()  # created groq client only when needed

    if not context.strip():                         # Sometimes fuzzy search cannot find anything useful so don't call llm
        return "No relevant info found in PDF."

    prompt = f"""
You are a strict AI assistant.
Answer ONLY from context.

Context:
{context}

Question:
{question}
"""

# Send the prompt to the Llama model through Groq

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content      # Extract and return only the generated answer text