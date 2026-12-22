from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1
)

personalities = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Explain accurately and concisely.",
    "You are a friendly cricket expert. Explain concepts using cricket examples."
]

question = "Explain what an LLM is."

for personality in personalities:

    print("\nPERSONALITY:", personality)

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print(reply.content)
    print("-" * 50)