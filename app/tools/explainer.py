from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from app.gemini import llm
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def explain(code: str):

    prompt = f"""
You are a senior software engineer.

Explain this code to a beginner.

Explain:

1. What the code does
2. Every important line
3. Why it works
4. Possible improvements

Code:

{code}
"""

    response = llm.invoke(prompt)

    return response.content