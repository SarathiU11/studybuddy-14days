
# Day 8 – Document Loading and Summarization

**Date:** 28 December 2026

## Objective

Learn how to load PDF, TXT, and web documents using LangChain document loaders and summarize their content using LLMs.

## 1. What I Learned

- Document loaders extract text from different file formats.
- PDFLoader loads PDF documents page by page.
- TextLoader loads text files.
- WebBaseLoader extracts content from web pages.
- Stuff summarization sends the entire document text in one prompt.
- Map-Reduce summarizes smaller chunks separately and combines their summaries.

## 2. Files Created

- `studybuddy/loaders.py`
- `daily/test_loaders.py`
- `data/ai_ml_notes.pdf`
- `data/ai_ml_notes.txt`
- `data/python_notes.txt`

## 3. Document Loading Results

Successfully loaded three documents from the data folder:

| Document | Loaded content |
|---|---|
| ai_ml_notes.pdf | 1 page |
| ai_ml_notes.txt | Text content |
| python_notes.txt | Text content |

Total loaded documents: **3**

## 4. Stuff vs Map-Reduce

### Stuff
- Combines the document text into one prompt.
- Simple and suitable for smaller documents.
- Can exceed the model's context limit with large documents.

### Map-Reduce
- Splits content into smaller chunks.
- Summarizes each chunk separately (Map).
- Combines the summaries into a final summary (Reduce).
- More suitable for large documents, but adds processing steps and may lose some details.

**Experiment note:** I tested Stuff on a Wikipedia page about Large Language Models and Map-Reduce on my one-page AI/ML PDF. Since the source documents were different and the PDF contained only one page, this experiment demonstrates the workflows but is not a fair comparison of summary quality or speed.

## 5. StudyBuddy Integration

Added a `summarise_chain()` function in `studybuddy/chains.py`.

Added `Summarise My Notes` to the Streamlit application.

The application now:
1. Loads PDF and TXT files from the data folder.
2. Combines their extracted text.
3. Sends the text to the LLM.
4. Displays the generated summary.

## 6. Key Takeaway

I learned how to load documents, inspect their metadata, and connect document summarization to a Streamlit application using LangChain.

## Status

Day 8 completed.
