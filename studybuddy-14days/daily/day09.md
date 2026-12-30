
# Day 9 – Text Splitting and Embeddings

**Date:** 29 December 2026

## 1. Concepts Learned

- Chunking breaks large documents into smaller pieces.
- RecursiveCharacterTextSplitter preserves natural text boundaries where possible.
- Chunk overlap helps retain context between consecutive chunks.
- Embeddings convert text into numerical vectors.
- Cosine similarity measures the similarity between two vectors.
- Hugging Face provides local embedding models.

## 2. Chunk Size Experiment

| Chunk size | Chunks generated |
|---:|---:|
| 300 | 7 |
| 1000 | 3 |
| 2000 | 3 |

### Selected Configuration

- Chunk size: 1000
- Chunk overlap: 200

Reason: A reasonable starting configuration for the current StudyBuddy notes, balancing context and the number of chunks.

## 3. Embedding Experiment

Model: sentence-transformers/all-MiniLM-L6-v2

Sentences tested: 6

Unique sentence pairs compared: 15

Topics:
- Related: Python programming.
- Unrelated: Gardening, solar system, and cooking.

Cosine similarity scores were generated using scikit-learn.

**Observation:** Record the actual similarity scores from the terminal experiment here. Related sentences should generally have higher similarity scores than unrelated sentences.

## 4. Project Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)`
- `get_embeddings()`

The functions split loaded documents into overlapping chunks and generate local Hugging Face embeddings.

## 5. Key Takeaway

I learned how document chunking and embeddings prepare text for semantic search, which is an important foundation for Retrieval-Augmented Generation (RAG).

## Status

Day 9 implementation completed.