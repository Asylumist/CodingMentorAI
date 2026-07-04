from app.chat import llm
from app.gemini import llm

def summarize_project(project_code):

    prompt = f"""
You are a senior software architect.

Summarize this Python project.

Include:

# Project Overview

Explain in 2-3 sentences what this project does.

# Main Modules

List the important files and their purpose.

# Architecture

Describe how the project is organized.

# Technologies

List the frameworks, libraries, and APIs used.

# Data Flow

Explain how information flows through the project.

# Strengths

Mention what the project does well.

# Improvements

Suggest ways to improve the project.

Project:

{project_code}
"""

    return llm.invoke(prompt).content