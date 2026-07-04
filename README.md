
# 🤖 Coding Mentor Agent

An AI coding assistant built with Gemini and LangGraph.

## Features

- AI Code Review
- AI Project Summary
- AI Code Scoring
- AI Test Generation
- Memory
- Planner Agent
- Router Agent

## Tech Stack

- Gemini 2.5 Flash
- LangGraph
- LangChain
- Streamlit
- SQLite
## 🏗️ Architecture

```text
                 User
                   │
                   ▼
            Streamlit UI
                   │
                   ▼
          LangGraph Workflow
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
   Router Agent        Planner Agent
         │
         ▼
 ┌───────────────┬───────────────┬──────────────┬─────────────┐
 ▼               ▼               ▼              ▼
Summary      Code Review     AI Scoring    Test Generator
         │
         ▼
   Report Generator
         │
         ▼
   SQLite Memory
```
## Architecture

User
↓
Router
↓
Planner
↓
Summary
↓
Reviewer
↓
Scorer
↓
Test Generator
↓
Chat

## Run

pip install -r requirements.txt

streamlit run web.py