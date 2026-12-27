# DAY 7 – StudyBuddy Web App with Streamlit

**Date:** 27/12/2026
**Project:** StudyBuddy – 14 Days of AI Agents

## 🎯 Objective

Convert the StudyBuddy command-line chatbot into a browser-based AI learning assistant using Streamlit.

## 📚 What I Learned

- What Streamlit is and how it simplifies Python web app development.
- How to build chat interfaces using `st.chat_input()` and `st.chat_message()`.
- How to maintain conversation history using `st.session_state`.
- How to create interactive sidebars, buttons, and expanders.
- How to integrate existing LangChain chains into a web application.

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq LLM
- Pydantic

## 🚀 Features

### 1. AI Chat Assistant

- Chat with StudyBuddy through a browser.
- Maintain conversation history.
- Use the Day 6 chatbot persona.

### 2. Topic Explanation

- Enter a topic in the sidebar.
- Click the **Explain** button.
- Generate a beginner-friendly explanation using `study_chain`.

### 3. Flashcard Generator

- Enter a topic.
- Click the **Flashcards** button.
- Generate structured flashcards using `make_flashcards`.
- Display each flashcard inside an expander.

## ▶️ How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

The application opens in your browser.

## 📂 Project Structure

```text
studybuddy-14days/
│
├── app.py
├── requirements.txt
├── README.md
│
├── daily/
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   ├── day06.md
│   └── day07.md
│
└── studybuddy/
    ├── llm.py
    ├── chains.py
    ├── schemas.py
    └── chat.py
```

## 📸 Screenshot

Add your actual application screenshot here:



## 🧠 Key Takeaway

Today I learned how to transform a command-line AI chatbot into an interactive web application using Streamlit.

I also integrated previously developed chatbot, explanation, and flashcard-generation functionalities into one interface.

## ⚠️ Challenges Faced

Document the actual errors you encountered and how you fixed them.

## ✅ Day 7 Checklist

- [x] Install Streamlit.
- [x] Create `app.py`.
- [x] Implement the chatbot interface.
- [x] Integrate the Explain feature.
- [x] Integrate the Flashcards feature.
- [x] Test all features.
- [x] Update `requirements.txt`.
- [x] Add application screenshot to README.
- [x] Commit and push changes.
- [x] Create Git tag `v0.1`.

## 🔗 GitHub

Repository: [https://github.com/SarathiU11/studybuddy-14days](https://github.com/SarathiU11/studybuddy-14days)

**Challenge:** #14DaysOfAIAgents
