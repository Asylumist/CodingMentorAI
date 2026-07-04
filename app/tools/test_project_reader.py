from app.tools.project_reader import read_project
from app.gemini import llm
text = read_project("your_project.zip")

print(text[:1000])