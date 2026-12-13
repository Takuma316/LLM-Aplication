from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from langchain_core.documents import Document

from ragas.testset import TestsetGenerator
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper

from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings

llm = ChatOllama(
    model="qwen3:14b",
    temperature=0
)

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

pdf = "data/sample1.pdf"

def docling_load_document(pdf):
    pipeline_options = PdfPipelineOptions(
    generate_picture_images = True,
    use_embedded_picture_images=True,
    )
    converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
    )
    result = converter.convert(pdf)
    doc = result.document
    return doc


#解析結果全て
docling_doc = docling_load_document(pdf)

#解析結果からMarkdownを取り出す
text = docling_doc.export_to_markdown()

#Ragas用のDocumentを作る
documents = [
    Document(
        page_content=text,
        metadata={"filename": pdf}
    )
]

generator_llm = LangchainLLMWrapper(llm)
generator_embeddings = LangchainEmbeddingsWrapper(embeddings)

generator = TestsetGenerator(
    llm=generator_llm,
    embedding_model=generator_embeddings
)

testset = generator.generate_with_langchain_docs(
    documents=documents,
    testset_size=4,
)

print(testset.to_pandas())
