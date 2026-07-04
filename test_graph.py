from app.graph.workflow import app

result = app.invoke(
    {
        "question": "Write a Python function to reverse a string.",
        "plan": "",
        "summary": "",
        "review": "",
        "score": "",
        "tests": "",
        "answer": "",
    }
)

print(result)