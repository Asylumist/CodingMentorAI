from typing import TypedDict
from app.agents.router import route
from langgraph.graph import StateGraph, END

from app.chat import chat
from app.agents.planner import plan_task
from app.tools.reviewer import review
from app.tools.project_summary import summarize_project
from app.tools.scorer import score_code
from app.tools.test_generator import generate_tests


class AgentState(TypedDict):

    question: str

    route: str

    plan: str

    summary: str

    review: str

    score: str

    tests: str

    answer: str


def planner_node(state):
    state["plan"] = plan_task(state["question"])
    return state


def summary_node(state):
    state["summary"] = summarize_project(state["question"])
    return state


def review_node(state):
    state["review"] = review(state["question"])
    return state


def score_node(state):
    state["score"] = score_code(state["question"])
    return state


def tests_node(state):
    state["tests"] = generate_tests(state["question"])
    return state

def next_step(state):

    return state["route"]

def chat_node(state):
    state["answer"] = chat(state["question"])
    return state

def router_node(state):

    state["route"] = route(state["question"])

    return state

builder = StateGraph(AgentState)

builder.add_node("router", router_node)
builder.add_node("planner", planner_node)
builder.add_node("summary", summary_node)
builder.add_node("review", review_node)
builder.add_node("score", score_node)
builder.add_node("tests", tests_node)
builder.add_node("chat", chat_node)

builder.set_entry_point("router")

builder.add_edge("planner", "summary")
builder.add_edge("summary", "review")
builder.add_edge("review", "score")
builder.add_edge("score", "tests")
builder.add_edge("tests", "chat")
builder.add_edge("chat", END)
builder.add_conditional_edges(
    "router",
    next_step,
    {
        "chat": "chat",
        "summary": "summary",
        "review": "review",
        "score": "score",
        "tests": "tests",
        "full": "planner",
    },
)
app = builder.compile()