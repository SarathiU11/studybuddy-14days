
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get relevant document chunks
retriever = get_retriever(k=3)


# Prompt tells the LLM to use only retrieved notes
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, an AI learning assistant.

        Answer the question using ONLY the provided context.

        Rules:
        1. Do not use outside knowledge.
        2. If the answer is not available in the context,
           say exactly: "I don't know from these notes."
        3. Keep the answer simple and beginner-friendly.
        4. Mention the source files and page numbers
           supporting your answer.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# Format retrieved documents with source information
def format_docs(docs):

    if not docs:
        return "No relevant documents found."

    return "\n\n".join(
        f"[Source: {doc.metadata.get('source', 'Unknown')} | "
        f"Page: {doc.metadata.get('page', 'N/A')}]\n"
        f"{doc.page_content}"
        for doc in docs
    )


# Build RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Function to retrieve sources separately for the app
def ask_notes(question):

    docs = retriever.invoke(question)

    answer = rag_chain.invoke(question)

    sources = []

    for doc in docs:
        source = {
            "file": doc.metadata.get("source", "Unknown"),
            "page": doc.metadata.get("page", "N/A")
        }

        if source not in sources:
            sources.append(source)

    return answer, sources
