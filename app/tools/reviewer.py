from app.gemini import llm


def review(code):
    prompt = f"""
You are an expert Python code reviewer.

Review the following code and provide:

1. Bugs
2. Performance improvements
3. Readability improvements
4. Security issues
5. Best practices

Code:

{code}
"""

    print("=== REVIEWER PROMPT ===")
    print(prompt)

    if not prompt.strip():
        raise ValueError("Reviewer prompt is empty.")

    response = llm.invoke(prompt)
    return response.content