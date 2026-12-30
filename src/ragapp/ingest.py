"""dlt pipeline that loads the knowledge base. Run with: python -m ragapp.ingest

Writes to PostgreSQL when DATABASE_URL is set, otherwise to a local DuckDB file.
"""

import dlt

from ragapp.config import Settings, get_settings
from ragapp.data import fetch_documents


def run_ingestion(settings: Settings) -> int:
    documents = fetch_documents(settings.data_source)
    if not documents:
        raise ValueError(f"No documents found in {settings.data_source}")
    if settings.database_url:
        destination = dlt.destinations.postgres(credentials=settings.database_url)
    else:
        destination = dlt.destinations.duckdb("local.duckdb")
    pipeline = dlt.pipeline("knowledge_base", destination=destination, dataset_name="knowledge")
    # A failed earlier load would otherwise be retried instead of loading these documents.
    pipeline.abort_packages()
    # "replace" also drops documents that were deleted at the source.
    resource = dlt.resource(
        documents, name="documents", primary_key="id", write_disposition="replace"
    )
    pipeline.run(resource).raise_on_failed_jobs()
    return len(documents)


if __name__ == "__main__":
    print(f"Loaded {run_ingestion(get_settings())} documents")
