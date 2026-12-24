
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# Initialize LLM and output parser
llm = get_llm()
parser = StrOutputParser()


# STEP 1: Explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, an educational assistant. "
        "Explain topics to a {level} learner in under 120 words. "
        "Use simple and clear English."
    ),
    (
        "human",
        "Explain {topic}."
    )
])


# Build explanation chain
explain_chain = explain_prompt | llm | parser


# STEP 2: Revision points prompt
revision_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short and useful revision bullet points.\n\n"
    "Explanation:\n{text}"
)


# Build complete study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | parser
)
