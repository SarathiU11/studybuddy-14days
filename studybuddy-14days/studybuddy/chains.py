
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Initialize LLM and output parser
llm = get_llm()
parser = StrOutputParser()


# --------------------------------
# DAY 4: EXPLANATION CHAIN
# --------------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, an educational assistant. "
        "Explain topics to a {level} learner in under 120 words. "
        "Use simple and clear English. "
        "Focus on Python, AI, ML and technology."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | parser


# --------------------------------
# DAY 4: REVISION CHAIN
# --------------------------------

revision_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short and useful revision bullet points.\n\n"
    "Explanation:\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | parser
)


# --------------------------------
# DAY 5: FLASHCARD GENERATION
# --------------------------------

def make_flashcards(topic: str) -> FlashcardSet:

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"""
        Create exactly 5 beginner-friendly flashcards about {topic}.

        Requirements:
        1. Each flashcard must have one question.
        2. Each flashcard must have one short answer.
        3. Questions must be clear.
        4. Answers must be factually accurate.
        5. Avoid duplicate questions.
        """
    )

    return result


# --------------------------------
# DAY 5: QUIZ GENERATION
# --------------------------------

def make_quiz(topic: str) -> QuizSet:

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly multiple-choice questions
        about {topic}.

        Requirements:
        1. Each question must have exactly 4 options.
        2. Only one option must be correct.
        3. Set correct_index to the zero-based index of the correct option.
        4. correct_index must be 0, 1, 2, or 3.
        5. Avoid duplicate questions.
        6. Ensure the correct answer is factually accurate.
        """
    )

    return result



# --------------------------------
# DAY 8: DOCUMENT SUMMARIZATION
# --------------------------------

def summarise_chain(text: str) -> str:

    summarise_prompt = ChatPromptTemplate.from_template(
        "Summarise the following document for a beginner "
        "using 5 clear bullet points.\n\n"
        "Document:\n{text}"
    )

    chain = summarise_prompt | llm | parser

    return chain.invoke({"text": text})

