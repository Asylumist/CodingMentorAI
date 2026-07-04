from app.graph.workflow import app, memory

print("=" * 50)
print("🤖 Coding Mentor Agent")
print("=" * 50)

while True:

    question = input("\nAsk your coding question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    result = app.invoke(
        {
            "question": question,
            "tool": "",
            "answer": ""
        }
    )

    print("\n🤖 Answer:\n")
    print(result["answer"])

print("\n===== Conversation History =====")

for question, answer in memory.get_history():

    print("-" * 50)
    print("Question:", question)
    print("Answer:", answer[:120], "...")