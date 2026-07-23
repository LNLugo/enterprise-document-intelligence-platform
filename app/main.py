import typer

from app.config.settings import settings
from app.ingestion.pipeline import IngestionPipeline

app = typer.Typer(
    help="Enterprise Document Intelligence Platform (EDIP)"
)


@app.command()
def ingest(pdf: str):
    """Ingest a PDF into the knowledge base."""
    pipeline = IngestionPipeline()

    documents = pipeline.ingest(pdf)

    typer.echo(f"Successfully loaded {len(documents)} pages.")


@app.command()
def search(query: str):
    """Search the knowledge base."""
    typer.echo(f"Searching for: {query}")


@app.command()
def config():
    """Display current configuration."""
    typer.echo(f"Model      : {settings.model_name}")
    typer.echo(f"Top K      : {settings.top_k}")
    typer.echo(f"API Key    : {settings.openai_api_key[:10]}...")


if __name__ == "__main__":
    app()