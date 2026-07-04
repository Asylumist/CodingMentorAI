from app.gemini import llm

def chat(question):
    response = llm.invoke(question)
    return response.content