import typer

from app.config.settings import settings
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

    chunks = pipeline.ingest(pdf)

    typer.secho(
        f"✓ Successfully created {len(chunks)} chunks.",
        fg=typer.colors.GREEN,
    )


@app.command()
def search(query: str):
    """
    Search the knowledge base.
    """
    typer.echo(f"Searching for: {query}")
    typer.echo("🚧 Search is not implemented yet.")


@app.command()
def config():
    """
    Display the current application configuration.
    """
    typer.echo("Current Configuration")
    typer.echo("---------------------")
    typer.echo(f"Chat Model       : {settings.chat_model}")
    typer.echo(f"Embedding Model  : {settings.embedding_model}")
    typer.echo(f"Chunk Size       : {settings.chunk_size}")
    typer.echo(f"Chunk Overlap    : {settings.chunk_overlap}")
    typer.echo(f"Top K            : {settings.top_k}")
    typer.echo(f"Vector DB        : {settings.vector_db}")
    typer.echo(f"Vector DB Path   : {settings.vector_db_path}")
    typer.echo(f"Collection       : {settings.collection_name}")
    typer.echo(f"API Key Loaded   : {'Yes' if settings.openai_api_key else 'No'}"
    )

@app.command()
def version():
    """
    Display EDIP version information.
    """
    typer.echo("EDIP v0.1.0")


if __name__ == "__main__":
    app()