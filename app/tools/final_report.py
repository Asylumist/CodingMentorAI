from app.gemini import llm
def generate_report(
    project_name,
    summary,
    review,
    tests=None,
):
    """
    Generate a complete Markdown report.
    """

    report = f"""# 🤖 AI Project Analysis Report

---

## 📁 Project

**{project_name}**

---

## 📖 Project Summary

{summary}

---

## 📝 Project Review

{review}
"""
    if tests and tests.strip():
        report += f"""

---

## 🧪 Suggested Unit Tests

```python
{tests}
```
"""

    return report