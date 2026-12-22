from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke([
    ("system", "You are a patient Python teacher."),
    ("human", "Explain Python functions in 3 simple lines.")
])

print(response.content)
