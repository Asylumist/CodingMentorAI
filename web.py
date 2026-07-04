import tempfile
import streamlit as st


from app.chat import chat
from app.graph.workflow import app
from app.database.db import init_db
from app.memory.memory import save_memory, get_history
init_db()

history = get_history(5)
from app.tools.file_reader import read_python_file
from app.tools.project_stats import project_stats
from app.tools.final_report import generate_report
from app.tools.test_generator import generate_tests
from app.tools.reviewer import review_code
from app.tools.scorer import score_code
from app.tools.project_summary import summarize_project
from app.tools.test_generator import generate_tests
# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="Coding Mentor Agent",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------
# HEADER
# ----------------------------

st.title("🤖 Coding Mentor Agent")
st.caption("AI-powered Coding Mentor using Gemini + LangGraph")
with st.sidebar:
    st.title("🤖 Coding Mentor")

    st.markdown("---")

    st.write("""
### Features

✅ AI Code Review

✅ AI Scoring

✅ Test Generation

✅ Project Summary

✅ Memory

✅ LangGraph Agent
""")

    st.markdown("---")

    st.info(
        "Built using Gemini 2.5 Flash + LangGraph"
    )
# ----------------------------
# SIDEBAR
# ----------------------------

with st.sidebar:
    st.title("🤖 Coding Mentor")

    st.markdown("---")

    st.write("""
### Features

✅ AI Code Review

✅ AI Scoring

✅ Test Generation

✅ Project Summary

✅ Memory

✅ LangGraph Agent
""")

    st.markdown("---")

    st.info(
        "Built using Gemini 2.5 Flash + LangGraph"
    )

    st.header("📚 Features")
    st.divider()

st.header("🧠 Recent History")

history = get_history(5)

if history:
    for item in history:
        with st.expander(item["question"]):
            st.markdown(item["answer"])
else:
    st.info("No previous analyses yet.")

for h in history:

    st.caption(h[3])

    st.write(f"**{h[0]}**")

    st.write(h[1][:50] + "...")
    st.success("Ask Coding Questions")
    st.success("Upload Python Projects")
    st.success("AI Planning")
    st.success("Project Summary")
    st.success("AI Code Review")
    st.success("AI Scorecard")
    st.success("Generate Unit Tests")
    st.success("Download Reports")


# ----------------------------
# INPUTS
# ----------------------------

question = st.text_area(
    "Ask a coding question:",
    height=170
)

uploaded_file = st.file_uploader(
    "Upload a Python (.py) file",
    type=["py"]
)

# ----------------------------
# ANALYZE
# ----------------------------

if st.button("🚀 Analyze"):
    # Require either a question or an uploaded file
    if not question.strip() and uploaded_file is None:
        st.error("Please ask a coding question or upload a Python file.")
        st.stop()

    # If a file was uploaded, process it
    if uploaded_file is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
            tmp.write(uploaded_file.read())
            file_path = tmp.name

        code = read_python_file(file_path)
        stats = project_stats(code)

        with st.spinner("Running AI Agents..."):
            result = app.invoke({
                "question": code,
                "plan": "",
                "summary": "",
                "review": "",
                "score": "",
                "tests": "",
                "answer": ""
            })

        plan = result.get("plan", "")
        summary = result.get("summary", "")
        report = result.get("review", "")
        score = result.get("score", "")
        tests = result.get("tests", "")
        answer = result.get("answer", "")

        final_report = generate_report(
            project_name=uploaded_file.name,
            summary=summary,
            review=report,
            tests=tests
        )

        save_memory("project", uploaded_file.name, final_report)
        st.success("Analysis Complete!")

        # Display results
        st.subheader("🧠 Execution Plan")
        st.markdown(plan)

        st.subheader("📊 Project Statistics")
        c1, c2, c3 = st.columns(3)

        c1.metric("AI Review", "✓")

        c2.metric("Tests", "Generated")

        c3.metric("Memory", "Saved")

        st.subheader("📈 AI Scorecard")
        st.markdown(score)

        st.subheader("📖 Project Summary")
        st.markdown(summary)

        st.subheader("📝 Code Review")
        st.markdown(report)

        tests_text = generate_tests(code)
        st.subheader("🧪 Generated Unit Tests")
        st.code(tests_text, language="python")

        st.subheader("📄 Final Report")
        st.markdown(final_report)

        col1, col2 = st.columns(2)
        with col1:
            st.download_button("📥 Download Tests", tests_text, file_name="generated_tests.py", mime="text/plain")
            st.download_button("📥 Download Review", report, file_name="review.md", mime="text/markdown")
        with col2:
            st.download_button("📥 Download Scorecard", score, file_name="scorecard.md", mime="text/markdown")
            st.download_button("📥 Download Final Report", final_report, file_name="project_report.md", mime="text/markdown")

        # Save analysis to history
        save_memory("project", report)

    # If only a question was provided, run chat-style agent
    elif question.strip():
        with st.spinner("Thinking..."):
            result = app.invoke({
                "question": question,
                "plan": "",
                "summary": "",
                "review": "",
                "score": "",
                "tests": "",
                "answer": ""
            })

        st.success("Done!")
        st.subheader("🤖 AI Response")
        st.write(result.get("answer", ""))
        save_memory("chat", question, result.get("answer", ""))