
from studybuddy.chat import chat

history = []

print("StudyBuddy Chat")
print("Type 'exit' to stop.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() in {"exit", "quit"}:
        print("StudyBuddy: Goodbye!")
        break

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)
