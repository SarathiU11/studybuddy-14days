from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader
)

# Load PDF
pdf_pages = PyPDFLoader("data/ai_ml_notes.pdf").load()

# Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

print("PDF documents:", len(pdf_pages))
print("PDF metadata:", pdf_pages[0].metadata)

print("\nWeb documents:", len(web_docs))
print("Web metadata:", web_docs[0].metadata)

print("\nWeb content preview:")
print(web_docs[0].page_content[:1000])

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Stuff summarization
prompt = ChatPromptTemplate.from_template(
    "Summarise this document for a beginner in 5 bullet points:\n\n{text}"
)

summarise_chain = prompt | get_llm() | StrOutputParser()

web_summary = summarise_chain.invoke({
    "text": web_docs[0].page_content[:8000]
})

print("\n===== STUFF SUMMARY =====")
print(web_summary)


# Map-Reduce summarization using PDF pages

page_summaries = summarise_chain.batch([
    {"text": page.page_content}
    for page in pdf_pages
])

final_summary = summarise_chain.invoke({
    "text": "\n\n".join(page_summaries)
})

print("\n===== MAP-REDUCE SUMMARY =====")
print(final_summary)