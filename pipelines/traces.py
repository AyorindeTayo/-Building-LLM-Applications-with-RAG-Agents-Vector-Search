"""Workshop: copy LLM conversations from PostgreSQL to DuckDB with dlt and analyse them.

uv run python pipelines/traces.py
"""

import dlt
import psycopg
from psycopg.rows import dict_row

from ragapp.config import get_settings

SUMMARY = """
SELECT mode, count(*) AS calls, avg(response_seconds) AS avg_seconds,
       sum(input_tokens + output_tokens) AS tokens, sum(cost_usd) AS cost_usd
FROM conversations GROUP BY mode ORDER BY calls DESC
"""


@dlt.resource(name="conversations", primary_key="id", write_disposition="merge")
def conversations(
    database_url: str,
    # dlt remembers the newest created_at, so later runs only copy new rows.
    created_at=dlt.sources.incremental("created_at"),  # noqa: B008
):
    query = """SELECT * FROM conversations
               WHERE %(since)s::timestamptz IS NULL OR created_at >= %(since)s"""
    with psycopg.connect(database_url, row_factory=dict_row) as conn:
        for row in conn.execute(query, {"since": created_at.last_value}):
            yield {**row, "id": str(row["id"])}


def main() -> None:
    database_url = get_settings().database_url
    if not database_url:
        raise SystemExit("Set DATABASE_URL first (see .env.example)")
    pipeline = dlt.pipeline(
        "llm_traces", destination=dlt.destinations.duckdb("traces.duckdb"), dataset_name="llm"
    )
    pipeline.run(conversations(database_url)).raise_on_failed_jobs()
    with pipeline.sql_client() as client, client.execute_query(SUMMARY) as cursor:
        print(cursor.df())


if __name__ == "__main__":
    main()
