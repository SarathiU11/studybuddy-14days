
# Day 10 – Vector Stores and Retrievers

**Date:** 30 December 2026

## 1. Concepts Learned

- Vector stores save document chunks and their embeddings.
- Chroma is a local vector database.
- Semantic search retrieves information based on meaning.
- Retrievers return relevant document chunks for a question.
- k controls the maximum number of retrieved chunks.
- MMR balances relevance and diversity.

## 2. Chroma Implementation

Created a persistent Chroma database using:

- Collection: studybuddy
- Embedding model: all-MiniLM-L6-v2
- Persistence directory: chroma_db
- Indexed chunks: 3

Implemented in studybuddy/kb.py:
- split_docs()
- get_embeddings()
- build_index()
- get_retriever()

Verified that repeated execution does not add duplicate documents.

## 3. Retrieval Experiment

Tested five questions about:
- Python
- Machine Learning
- Deep Learning
- Neural Networks
- Artificial Intelligence

Reviewed retrieved passages and their source metadata.

## 4. k Comparison

| Configuration | Results returned |
|---|---:|
| k=2 | 2 |
| k=6 | 3 |

The database contained only 3 chunks, so k=6 returned all 3 available chunks.

The k=6 search also included an unrelated Python passage.

## 5. Similarity Search vs MMR

Both methods returned the same 3 chunks for the tested question.

Observation:
The current dataset is too small and contains overlapping AI/ML content to demonstrate a clear difference between similarity search and MMR.

## 6. Key Takeaway

I learned how Chroma stores embeddings persistently and how retrievers perform semantic search. I also explored how k and MMR influence document retrieval.

## 7. Files Created

- studybuddy/kb.py
- daily/test_retrieval.py
- daily/test_k_comparison.py
- daily/test_mmr.py
- daily/day10.md
