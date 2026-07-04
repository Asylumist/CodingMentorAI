from app.agents.planner import plan
from app.agents.router import route


print("=" * 50)
print("🤖 Coding Mentor Agent")
print("=" * 50)

question = input("\nAsk your coding question:\n\n")

print("\n🧠 Thinking...")

tool = plan(question)

print(f"\nPlanner selected: {tool}")

print("\n🛠 Using tool...")

answer = route(tool, question)

print("\n" + "=" * 50)
print(answer)
print("=" * 50)