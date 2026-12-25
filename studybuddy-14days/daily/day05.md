# Day 5 – Structured Output: Flashcards and Quizzes

**Date:** 25 December 2026

## Objective

Learn how to generate structured data using LangChain and Pydantic instead of relying on plain-text LLM responses.

## Concepts Learned

### 1. Structured Output

- Plain-text responses are difficult for applications to process reliably.
- Structured output returns data in a predefined format.
- Applications can access individual fields directly.

### 2. Pydantic

- Pydantic validates Python data using defined models.
- `BaseModel` defines the structure of the data.
- `Field()` adds descriptions and validation rules.
- `ge` and `le` define minimum and maximum values.

### 3. LangChain `with_structured_output()`

- Converts LLM responses into structured Python objects.
- Works with Pydantic models.
- Makes generated data easier to use in applications.

## Implementation

Created the following files:

```text
studybuddy/
├── schemas.py
└── chains.py

daily/
└── test_quiz.py
```

### 1. Flashcard Generation

Implemented `make_flashcards(topic)`.

- Accepts a topic as input.
- Generates five beginner-friendly flashcards.
- Each flashcard contains a question and answer.
- Returns a validated `FlashcardSet` object.

### 2. Quiz Generation

Implemented `make_quiz(topic)`.

- Generates three multiple-choice questions.
- Each question contains four options.
- Stores the correct answer using `correct_index`.
- Validates that the correct index is between 0 and 3.

### 3. Terminal Quiz

Created a terminal-based quiz application.

Features:

- Displays questions and four options.
- Accepts answers from the user.
- Checks answers automatically.
- Calculates and displays the final score.

## Important Learning

**Structured output does not guarantee factual accuracy.**

Pydantic validates the structure and constraints of the generated response. It does not independently verify whether the generated answers are factually correct.

## Key Takeaways

- Understood the difference between plain text and structured output.
- Learned to create Pydantic models.
- Used `with_structured_output()` with LangChain.
- Implemented flashcard and quiz generation.
- Practiced validation of generated data.


## Next Step

**Day 6:** Continue building StudyBuddy by adding the next AI application capability.
