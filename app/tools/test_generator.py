from langchain_google_genai import ChatGoogleGenerativeAI
from app.gemini import llm
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
)

def generate_tests(code):

    prompt = f"""
You are a senior Python developer.

Generate high-quality pytest unit tests for this code.

Requirements:
- Use pytest
- Cover normal cases
- Cover edge cases
- Add comments where helpful

Code:

{code}
"""

    return llm.invoke(prompt).content