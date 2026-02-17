import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_sql(question: str):

    system_prompt = """
    You are an expert SQLite SQL generator.
    Only generate SELECT queries.
    Never generate DELETE, UPDATE, INSERT, DROP.
    Table schema:
    employees(id, name, department, salary)
    Return only pure SQL.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()
