from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption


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
    text = result.document.export_to_markdown()
    return text
