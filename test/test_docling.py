from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.types.doc import TableItem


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
    text = result.document
    return text

doc = docling_load_document("data/sample1.pdf")

table = doc.tables[0]

print("===== 表単体 =====")
print(table.export_to_markdown(doc=doc))
print("===== 全体 =====")
print(doc.export_to_markdown())