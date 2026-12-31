
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all
from studybuddy.rag import ask_notes


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your personal AI learning assistant | Version 0.2")


# --------------------------------
# SESSION STATE
# --------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "summary" not in st.session_state:
    st.session_state.summary = None

if "rag_answer" not in st.session_state:
    st.session_state.rag_answer = None

if "rag_sources" not in st.session_state:
    st.session_state.rag_sources = []


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="Example: Python loops"
)


# Explain topic
if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            st.session_state.explanation = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })
    else:
        st.sidebar.warning("Please enter a topic.")


# Generate flashcards
if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            st.session_state.flashcards = make_flashcards(topic)
    else:
        st.sidebar.warning("Please enter a topic.")


# Summarise documents
if st.sidebar.button("Summarise My Notes", use_container_width=True):
    try:
        with st.spinner("Loading and summarising your notes..."):

            documents = load_all("data")

            if documents:
                combined_text = "\n\n".join(
                    doc.page_content
                    for doc in documents
                )

                st.session_state.summary = summarise_chain(
                    combined_text
                )
            else:
                st.session_state.summary = None
                st.sidebar.warning(
                    "No PDF or TXT documents found in the data folder."
                )

    except Exception as e:
        st.error(f"Summarisation failed: {e}")


# --------------------------------
# ASK MY NOTES - RAG
# --------------------------------

st.sidebar.divider()
st.sidebar.subheader("📚 Ask My Notes")

rag_question = st.sidebar.text_input(
    "Ask a question from your documents",
    key="rag_question",
    placeholder="What is machine learning?"
)

if st.sidebar.button("Search My Notes", use_container_width=True):

    if rag_question.strip():

        try:
            with st.spinner("Searching your notes and generating an answer..."):

                answer, sources = ask_notes(rag_question)

                st.session_state.rag_answer = answer
                st.session_state.rag_sources = sources

        except Exception as e:
            st.error(f"RAG search failed: {e}")

    else:
        st.sidebar.warning("Please enter a question.")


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
# DOCUMENT SUMMARY OUTPUT
# --------------------------------

if st.session_state.summary:
    st.subheader("📄 Your Notes Summary")
    st.write(st.session_state.summary)


# --------------------------------
# RAG ANSWER OUTPUT
# --------------------------------

if st.session_state.rag_answer:
    st.subheader("🔎 Answer From Your Notes")

    st.write(st.session_state.rag_answer)

    with st.expander("📂 View retrieved sources"):
        if st.session_state.rag_sources:
            for source in st.session_state.rag_sources:
                st.write(
                    f"**File:** {source['file']}  \n"
                    f"**Page:** {source['page']}"
                )
        else:
            st.write("No source documents retrieved.")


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
