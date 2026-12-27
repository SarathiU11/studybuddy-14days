# Day 6 – A Chatbot That Remembers

**Date:** 26 December 2026

## Objective

Understand how LLMs maintain conversational context using message history and build a terminal-based chatbot with short-term conversation memory.

## Concepts Learned

### 1. Stateless LLMs

- LLMs are stateless by default.
- Each new model call starts without previous conversation context.
- To maintain context, applications must send conversation history with every request.

### 2. Chat History

Learned about LangChain message types:

- `SystemMessage` – Defines the chatbot's behavior and personality.
- `HumanMessage` – Stores user messages.
- `AIMessage` – Stores AI responses.

The chatbot stores both user messages and AI responses in a Python list.

### 3. History Trimming

Long conversations increase token usage, response time, and context-window consumption.

Implemented a trimming rule:

```python
history = [history[0]] + history[1:][-4:]
```

This preserves the system message and the last four conversation messages.

### 4. StudyBuddy Persona

Created a system message defining StudyBuddy's behavior:

- Friendly study assistant for beginners.
- Explains concepts in simple English.
- Focuses on Python, AI, ML, and technology.
- Encourages learning.
- Ends explanations with a check-your-understanding question.

## Implementation

Created the following project files:

```text
studybuddy/
└── chat.py

daily/
└── test_chat.py
```

### Chat Function

Implemented:

```python
chat(history, user_text)
```

The function:

1. Initializes conversation history.
2. Adds the user's message.
3. Sends the complete available history to the LLM.
4. Stores the AI response.
5. Trims older messages.
6. Returns the response and updated history.

## Practical Experiment

Tested StudyBuddy using the following conversation:

1. My name is Sarathi.
2. My exam date is January 15.
3. Explain what Python loops are.
4. Explain what Python loops are again.
5. What is my name and exam date?

### Observation After Trimming

StudyBuddy could no longer recall my name and exam date.

**Reason:** The trimming rule removed the older messages containing those details. The LLM received only the system message and the most recent four messages.

### Key Learning

Conversation history provides short-term memory to an LLM application. When older messages are removed, the model may lose access to information contained in those messages.

## Important Takeaways

- Understood why LLMs are stateless.
- Learned how LangChain messages work.
- Implemented conversational history.
- Created a chatbot with a system persona.
- Understood token usage and context-window limitations.
- Experimented with conversation-history trimming.

## Day 6 Status

- [x] Created `studybuddy/chat.py`.
- [x] Created terminal chatbot.
- [x] Added StudyBuddy system persona.
- [x] Stored user and AI messages.
- [x] Implemented history trimming.
- [x] Tested memory loss after trimming.
- [x] Compared behavior without trimming.
- [x] Committed and pushed Day 6 files to GitHub.

## Next Step

Continue developing StudyBuddy by learning the next AI agent concept in Day 7.
