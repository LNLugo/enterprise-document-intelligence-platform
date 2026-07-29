import typer
from app.evaluation.evaluator import Evaluator
from app.config.settings import settings
from app.ingestion.pipeline import IngestionPipeline

app = typer.Typer(
    name="edip",
    help="Enterprise Document Intelligence Platform (EDIP)",
    no_args_is_help=True,
)


# ----------------------------------------------------------------------
# INGEST
# ----------------------------------------------------------------------
@app.command()
def ingest(
    pdf: str = typer.Argument(
        ...,
        help="Path to the PDF document to ingest.",
    ),
):
    """
    Index a PDF into the vector database.
    """

    pipeline = IngestionPipeline()
    result = pipeline.ingest(pdf)

    typer.echo("")
    typer.echo("=" * 70)
    typer.echo("EDIP Document Indexing")
    typer.echo("=" * 70)
    typer.echo(f"Document : {result.document_name}")
    typer.echo(f"Pages    : {result.pages}")
    typer.echo(f"Chunks   : {result.chunks}")
    typer.echo(f"Vectors  : {result.vectors}")
    typer.echo(f"Time     : {result.duration_seconds:.2f} sec")
    typer.echo("")


# ----------------------------------------------------------------------
# SEARCH
# ----------------------------------------------------------------------
@app.command()
def search(
    query: str = typer.Argument(
        ...,
        help="Question or phrase to search for.",
    ),
    k: int = typer.Option(
        5,
        "--k",
        "-k",
        help="Maximum number of results.",
    ),
):
    """
    Search indexed documents using semantic similarity.
    """

    from app.retrieval.retrieval_service import RetrievalService

    service = RetrievalService()

    result = service.search(query=query, k=k)

    typer.echo("")
    typer.echo("=" * 70)
    typer.echo("EDIP Semantic Search")
    typer.echo("=" * 70)
    typer.echo(f"Query    : {result.query}")
    typer.echo(f"Results  : {result.total_results}")
    typer.echo(f"Latency  : {result.latency_seconds:.3f} sec")
    typer.echo("")

    for i, hit in enumerate(result.results, start=1):

        doc = hit.document

        typer.echo(f"[{i}]")
        typer.echo(f"Distance : {hit.score:.4f}")
        typer.echo(f"Source   : {doc.metadata.get('source', 'Unknown')}")
        typer.echo(f"Page     : {doc.metadata.get('page', 'Unknown')}")
        typer.echo("")
        typer.echo(doc.page_content[:500].strip())
        typer.echo("")
        typer.echo("-" * 70)

    typer.echo("")


# ----------------------------------------------------------------------
# ASK
# ----------------------------------------------------------------------
@app.command()
def ask(
    question: str,
    k: int = typer.Option(5, help="Number of chunks to retrieve."),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Display telemetry and diagnostics.",
    ),
):
    """
    Ask questions using Retrieval-Augmented Generation.
    """

    from app.rag.rag_service import RAGService

    service = RAGService()

    result = service.ask(
        question=question,
        k=k,
    )

    typer.echo()

    typer.echo("=" * 70)
    typer.echo("Question")
    typer.echo("=" * 70)
    typer.echo(question)

    typer.echo()
    typer.echo("=" * 70)
    typer.echo("Answer")
    typer.echo("=" * 70)
    typer.echo(result.answer)

    typer.echo()
    typer.echo("=" * 70)
    typer.echo("Sources")
    typer.echo("=" * 70)

    for source in result.sources:
        typer.echo(
            f"{source.document} "
            f"(page {source.page}, score={source.score:.3f})"
        )

    if verbose:
        trace = result.trace

        typer.echo()
        typer.echo("=" * 70)
        typer.echo("Diagnostics")
        typer.echo("=" * 70)

        if trace is not None:
            typer.echo(f"Trace ID : {trace.trace_id}")
    # ----------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------
@app.command()
@app.command()
def evaluate(dataset: str):
    """
    Evaluate the RAG system.
    """

    evaluator = Evaluator()

    summary, results = evaluator.run(dataset)

    typer.echo("")
    typer.echo("=" * 70)
    typer.echo("EDIP Evaluation Report")
    typer.echo("=" * 70)

    typer.echo(f"Dataset            : {summary.dataset}")
    typer.echo(f"Questions          : {summary.total_questions}")
    typer.echo(f"Passed             : {summary.passed}")
    typer.echo(
        f"Keyword Accuracy   : {summary.average_keyword_score:.1%}"
    )
    typer.echo(
        f"Average Latency    : {summary.average_latency:.2f} sec"
    )

    typer.echo("")
    typer.echo("-" * 70)

    for result in results:
        status = "PASS" if result.passed else "FAIL"

        typer.echo(f"[{status}] {result.question}")
        typer.echo(f"  Score   : {result.keyword_score:.1%}")
        typer.echo(f"  Sources : {result.sources}")
        typer.echo(f"  Latency : {result.latency_seconds:.2f} sec")
        typer.echo("")

@app.command()
def config():
    """
    Display current EDIP configuration.
    """

    typer.echo("")
    typer.echo("=" * 70)
    typer.echo("Configuration")
    typer.echo("=" * 70)
    typer.echo(f"Chat Model      : {settings.chat_model}")
    typer.echo(f"Embedding Model : {settings.embedding_model}")
    typer.echo(f"Collection      : {settings.collection_name}")
    typer.echo(f"Vector DB       : {settings.vector_db_path}")
    typer.echo(f"Top K           : {settings.top_k}")
    typer.echo("")


# ----------------------------------------------------------------------
# VERSION
# ----------------------------------------------------------------------
@app.command()
def version():
    """
    Display version information.
    """

    typer.echo("")
    typer.echo("Enterprise Document Intelligence Platform")
    typer.echo("Version 0.6.0")
    typer.echo("Phase 4 - Retrieval Augmented Generation")
    typer.echo("")


# ----------------------------------------------------------------------
# ENTRY POINT
# ----------------------------------------------------------------------
if __name__ == "__main__":
    app()