# Day 3 – Open and Closed Models: Groq, Ollama and LangChain

## 1. What I learned

- Difference between open-weight and closed models.
- Groq provides cloud-based LLM inference.
- Ollama allows running models locally.
- LangChain provides integrations for different model providers.
- `langchain-ollama` connects LangChain with Ollama.

## 2. Local Model Implementation

**Model:** Qwen 2.5 (1.5B)

**Runtime:** Ollama

**Integration:** LangChain Ollama

**Model size:** 986 MB

### Test result

| Metric | Result |
|---|---|
| Model | Qwen 2.5 1.5B |
| Provider | Ollama |
| Execution | Local |
| Response time | 11.43 seconds |
| Status | Successful |

### Test prompt

What is generative AI? Explain in one sentence.

### Generated response

Generative artificial intelligence refers to machine learning models that can generate new content similar to existing data, often used for tasks like image and text generation.

## 3. Model Comparison

| Model | Provider | Response time | Quality (1–5) |
|---|---|---|---|
| Groq large | Groq | Pending | Pending |
| Groq small | Groq | Pending | Pending |
| Qwen 2.5 1.5B | Ollama | 11.43 seconds | 4/5 |

*Groq comparison will be added after testing.*

## 4. Key Takeaway

I successfully ran a local AI model using Ollama and connected it with LangChain.

My next objective is to make StudyBuddy provider-independent by switching between Groq and Ollama using the `LLM_PROVIDER` environment variable.