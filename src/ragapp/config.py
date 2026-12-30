"""All configuration comes from environment variables (or a local .env file)."""

from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_ignore_empty=True)

    # LLM. Any provider with an OpenAI-compatible Responses API works by setting llm_base_url.
    openai_api_key: str | None = None
    llm_base_url: str | None = None
    llm_model: str = "gpt-5.4-mini"
    # USD per 1M tokens. Look these up for your model; 0 means cost is not tracked.
    llm_input_price: float = 0.0
    llm_output_price: float = 0.0

    # Knowledge base: a local JSON file or an http(s) URL.
    data_source: str = "data/sample_docs.json"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    # Best mode on the sample data, measured with evals/retrieval.py. Re-check on your own data.
    search_mode: str = "vector"

    # Empty means: read documents from data_source and do not store conversations.
    database_url: str | None = None

    # Required by POST /ingest. The endpoint is disabled while this is empty.
    ingest_token: str | None = None

    langsmith_tracing: bool = False


@lru_cache
def get_settings() -> Settings:
    load_dotenv()  # LangSmith reads its LANGSMITH_* variables from the environment directly.
    return Settings()
