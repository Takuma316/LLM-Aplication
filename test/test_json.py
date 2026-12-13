import os
import sys
sys.path.insert(0, os.getcwd())
import json
from src.document_loader import docling_load_document
from src.text_splitter import split_text
from src.vector_store import create_vector_store
from src.retriever import create_retriever
from src.prompt import prompt
from src.llm import llm
from langchain_core.output_parsers import StrOutputParser


pdf = "data/sample1.pdf"

text = docling_load_document(pdf)
chunks = split_text(text)
db = create_vector_store(chunks)
retriever = create_retriever(db)

chain =  prompt | llm| StrOutputParser()

with open("test/eval_dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

ragas_data = []

for item in data:
    question = item["question"]
    reference = item["expected_answer"] 
    docs = retriever.invoke(question)
    contexts = [doc.page_content for doc in docs]
    answer = chain.invoke({
        "context": docs,
        "question": question
    })

    ragas_data.append({
        "question": question,
        "contexts": contexts,
        "answer": answer,
        "reference": reference
    })

