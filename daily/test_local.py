
import time
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen2.5:1.5b"
)

prompt = "What is generative AI? Explain in one sentence."

start = time.time()

response = model.invoke(prompt)

end = time.time()

print("Model: Qwen 2.5 1.5B")
print("Answer:", response.content)
print("Response time:", round(end - start, 2), "seconds")
