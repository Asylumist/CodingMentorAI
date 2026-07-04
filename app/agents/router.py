from app.gemini import llm


def route(user_input: str):

    prompt = f"""
You are a routing agent.

Choose ONE of these:

chat
summary
review
score
tests
full

User request:

{user_input}

Return ONLY the route name.
"""

    response = llm.invoke(prompt).content.lower().strip()

    valid = {
        "chat",
        "summary",
        "review",
        "score",
        "tests",
        "full",
    }

    if response not in valid:
        return "full"

    return response