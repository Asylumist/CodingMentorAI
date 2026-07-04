from app.tools.explainer import explain

code = """
x = 10
print(x)
"""

prompt = explain(code)

print(prompt)