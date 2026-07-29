import typer

from app.ingestion.pipeline import IngestionPipeline

app = typer.Typer(
    help="Enterprise Document Intelligence Platform (EDIP)"
)


@app.command()
def ingest(pdf: str):
    """
    Ingest a PDF into the knowledge base.
    """
    pipeline = IngestionPipeline()

    result = pipeline.ingest(pdf)

    typer.echo("")
    typer.echo("=" * 50)
    typer.echo("EDIP Indexing Complete")
    typer.echo("=" * 50)
    typer.echo(f"Document : {result.document_name}")
    typer.echo(f"Pages    : {result.pages}")
    typer.echo(f"Chunks   : {result.chunks}")
    typer.echo(f"Vectors  : {result.vectors}")
    typer.echo(f"Time     : {result.duration_seconds:.2f} sec")
    typer.echo("")


@app.command()
def version():
    typer.echo("EDIP 0.2.0")


if __name__ == "__main__":
    app()