from app.gemini import llm


def plan_task(user_input):
    prompt = f"""
You are an AI Project Planner.

The user submitted this request:

{user_input}

Break the work into clear steps.

Return markdown.

Example:

## Plan

1. Read project
2. Understand architecture
3. Review code quality
4. Detect bugs
5. Generate unit tests
6. Produce scorecard
7. Produce final report
"""

    return llm.invoke(prompt).content