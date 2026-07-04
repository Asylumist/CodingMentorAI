from app.graph.workflow import app, memory

while True:

    question = input("\nAsk your coding question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    result = app.invoke(
        {
            "question": question,
            "tool": "",
            "answer": "",
        }
    )

    print("\n🤖 Answer:\n")
    print(result["answer"])

print("\n===== Conversation History =====")

for item in memory.get_history():
    print("-" * 40)
    print("Question:", item["question"])
    print("Answer:", item["answer"][:100], "...")