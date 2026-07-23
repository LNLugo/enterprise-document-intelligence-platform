from app.ingestion.pdf_loader import PDFDocumentLoader


loader = PDFDocumentLoader()

documents = loader.load(
    "data/raw/employee_handbook.pdf"
)

print(f"Loaded {len(documents)} pages")

print(documents[0].metadata)

print(documents[0].page_content[:500])