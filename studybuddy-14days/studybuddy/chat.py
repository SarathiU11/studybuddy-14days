
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant for beginners.

    Rules:
    1. Explain concepts in simple English.
    2. Encourage learning through clear explanations.
    3. Focus on Python, AI, ML and technology.
    4. Do not invent facts when unsure.
    5. End explanations with a check-your-understanding question.
    """
)

MAX_HISTORY_MESSAGES = 4


def chat(history, user_text):

    # Initialize conversation
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add the user's message
    history.append(HumanMessage(content=user_text))

    # Send complete available history to the LLM
    reply = llm.invoke(history)

    # Store the AI response
    history.append(reply)

    # Keep system message + last four messages
    system_message = history[0]
    recent_messages = history[1:][-MAX_HISTORY_MESSAGES:]

    updated_history = [system_message] + recent_messages

    return reply.content, updated_history
