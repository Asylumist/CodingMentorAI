from app.gemini import llm

def score_code(code):
    prompt = f"""
You are an expert software engineer.

Review the following code and give scores out of 10 for:

- Readability
- Code Quality
- Performance
- Security
- Best Practices

Then provide:

Overall Score: X/10

Code:

{code}
"""

    return llm.invoke(prompt).content