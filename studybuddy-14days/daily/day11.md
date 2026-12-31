# Day 11 – Build a RAG Chatbot With Sources

## Objective

Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using my own study documents and identifies the source documents.

## What I learned

- What RAG is and how it works.
- How a retriever searches relevant document chunks.
- How retrieved context is passed to an LLM.
- How to restrict answers to the available documents.
- How to display source filenames and page numbers.
- How to handle questions that cannot be answered from the knowledge base.

## Implementation

Created `studybuddy/rag.py` with:

- Chroma retriever using similarity search.
- RAG prompt using `ChatPromptTemplate`.
- Context formatting with source metadata.
- LLM response parsing using `StrOutputParser`.
- `ask_notes()` function to return an answer and retrieved source information.

Integrated the RAG functionality into `app.py` with an **Ask My Notes** section.

## Testing

Tested seven questions:

| Test | Question | Expected behaviour |
|---|---|---|
| 1 | What is Python? | Answer from notes |
| 2 | What is artificial intelligence? | Answer from notes |
| 3 | What is machine learning? | Answer from notes |
| 4 | Where is Python commonly used? | Answer from notes |
| 5 | How are AI and ML related? | Answer from notes |
| 6 | What is quantum teleportation? | Say information is unavailable |
| 7 | Who won the 2026 FIFA World Cup? | Say information is unavailable |

### Observed result

- 5 answerable questions received answers based on the study documents.
- 2 unanswerable questions returned: `I don't know from these notes.`
- Source filenames and page metadata were displayed.

**Testing result: 7/7 expected response behaviours observed.**

## Important observation

The current implementation retrieves up to three chunks. The displayed source list can include documents that are not directly relevant to the question.

This is an area for improvement: better relevance filtering and more precise source attribution.

## Key takeaway

RAG helps an LLM answer questions using external knowledge instead of relying only on its pretrained knowledge.

StudyBuddy can now retrieve information from my study notes, generate answers using that context, and show the retrieved document sources.

## Files created or updated

- `studybuddy/rag.py`
- `app.py`
- `daily/day11.md`

**Day 11 completed – RAG Chatbot With Sources.**