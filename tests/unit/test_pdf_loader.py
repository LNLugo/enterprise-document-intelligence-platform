from app.ingestion.pdf_loader import PDFDocumentLoader


def test_pdf_loader(sample_pdf):
    loader = PDFDocumentLoader()

    documents = loader.load(sample_pdf)

    assert len(documents) > 0