
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your personal AI learning assistant")


# --------------------------------
# SESSION STATE
# --------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="Example: Python loops"
)

if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            st.session_state.explanation = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            st.session_state.flashcards = make_flashcards(topic)
    else:
        st.sidebar.warning("Please enter a topic.")


# --------------------------------
# EXPLANATION OUTPUT
# --------------------------------

if st.session_state.explanation:
    st.subheader("📖 Explanation")
    st.write(st.session_state.explanation)


# --------------------------------
# FLASHCARD OUTPUT
# --------------------------------

if st.session_state.flashcards:
    st.subheader("🧠 Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards.cards,
        start=1
    ):
        with st.expander(f"Flashcard {index}: {card.question}"):
            st.write("**Answer:**", card.answer)


# --------------------------------
# CHAT HISTORY DISPLAY
# --------------------------------

st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.history:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)


# --------------------------------
# CHAT INPUT
# --------------------------------

if prompt := st.chat_input("Ask me anything you are studying"):

    with st.chat_message("user"):
        st.write(prompt)

    with st.spinner("StudyBuddy is thinking..."):
        reply, updated_history = chat(
            st.session_state.history,
            prompt
        )

        st.session_state.history = updated_history

    with st.chat_message("assistant"):
        st.write(reply)
