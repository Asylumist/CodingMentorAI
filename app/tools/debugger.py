from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from app.gemini import llm
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def debug(code: str):

    prompt = f"""
You are a senior software engineer.

The user has a bug.

Your job is to:

1. Find the bug.
2. Explain why it happens.
3. Show the corrected code.
4. Give one tip to avoid this mistake again.

User input:

{code}
"""

    response = llm.invoke(prompt)

    return response.content