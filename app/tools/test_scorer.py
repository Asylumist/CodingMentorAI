from app.tools.scorer import score_project
from app.gemini import llm
code = """
def add(a, b):
    return a + b
"""

print(score_project(code))