# Day 4 – Prompt Templates and First Chain

**Date:** 24 December 2026

## Concepts learned
- ChatPromptTemplate
- LCEL pipe operator (`|`)
- StrOutputParser
- Sequential chains
- Batch execution using `.batch()`
- Workflow vs AI Agent

## Implementation
- Created `studybuddy/chains.py`.
- Implemented `explain_chain`.
- Implemented `study_chain`.
- Tested three topics using batch execution.

## Results
- Python Dictionaries: Successful explanation.
- Machine Learning: Generated three revision points.
- Tokens: Correct AI-related explanation.
- Temperature: Initially interpreted as a physics concept.
- Context Window: Correct explanation.

## Key Learning
A workflow follows predefined steps, whereas an AI agent can decide which actions or tools to use to achieve its goal.

## Improvement
Added AI and technology context to the system prompt to reduce ambiguous topic interpretations.