from app.ingestion.pipeline import IngestionPipeline


def test_pipeline(sample_pdf):
    pipeline = IngestionPipeline()

    chunks = pipeline.ingest(sample_pdf)

    assert len(chunks) > 0