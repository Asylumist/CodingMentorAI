from app.tools.project_reader import read_project
from app.tools.project_reviewer import review_project
from app.gemini import llm
project = read_project("your_project.zip")

report = review_project(project)

print(report)