from src.document_loader import docling_load_document
from src.text_splitter import split_text
from src.vector_store import create_vector_store
from src.retriever import create_retriever
from src.prompt import prompt
from src.llm import llm
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


pdf = "data/sample1.pdf"

text = docling_load_document(pdf)
chunks = split_text(text)
db = create_vector_store(chunks)
retriever = create_retriever(db)

chain = (
    {"context": retriever, "question": RunnablePassthrough()} 
    | prompt
    | llm
    | StrOutputParser()
)

query = "このPDFの内容を要約してください。"

result = chain.invoke(query)

print(result)









