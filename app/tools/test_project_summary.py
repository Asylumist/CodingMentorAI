from app.tools.project_reader import read_project
from app.tools.project_summary import summarize_project
from app.gemini import llm
project = read_project("your_project.zip")

summary = summarize_project(project)

print(summary)