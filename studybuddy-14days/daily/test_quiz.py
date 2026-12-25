
from studybuddy.chains import make_quiz

quiz = make_quiz("Python")

score = 0

print("\n===== STUDYBUDDY PYTHON QUIZ =====\n")

for i, question in enumerate(quiz.questions, start=1):

    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    try:
        answer = int(input("Your answer (1-4): ")) - 1
    except ValueError:
        print("Invalid input. Skipping question.")
        continue

    if answer == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print("Correct answer:", question.options[question.correct_index])

print("\n===== QUIZ RESULT =====")
print(f"Your score: {score}/{len(quiz.questions)}")
