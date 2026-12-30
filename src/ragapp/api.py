"""HTTP API. Run with: uvicorn ragapp.api:app --reload"""

import logging
import secrets
import time
import uuid
from contextlib import asynccontextmanager
from typing import Annotated, Literal

import openai
from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel, Field

from ragapp.agent import run_agent
from ragapp.config import get_settings
from ragapp.data import load_documents
from ragapp.llm import LLM
from ragapp.monitoring import Monitor, UnknownConversation
from ragapp.rag import answer_question
from ragapp.search import build_searcher, fastembed_embedder

logger = logging.getLogger("ragapp")


def load_searcher(settings):
    documents = load_documents(settings.data_source, settings.database_url)
    embed = fastembed_embedder(settings.embedding_model)
    return build_searcher(settings.search_mode, documents, embed)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    app.state.searcher = load_searcher(settings)
    app.state.monitor = Monitor(settings.database_url)
    yield


app = FastAPI(title="LLM Zoomcamp RAG", lifespan=lifespan)


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    mode: Literal["rag", "rag_rewrite", "agent"] = "rag"


class Source(BaseModel):
    id: str
    section: str
    question: str


class AskResponse(BaseModel):
    conversation_id: str
    answer: str
    sources: list[Source]


class FeedbackRequest(BaseModel):
    conversation_id: uuid.UUID
    score: Literal[-1, 1]


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ask")
def ask(body: AskRequest, request: Request) -> AskResponse:
    settings = get_settings()
    if not settings.openai_api_key:
        raise HTTPException(503, "OPENAI_API_KEY is not set")
    llm = LLM.from_settings(settings)
    searcher = request.app.state.searcher
    started = time.perf_counter()
    try:
        if body.mode == "agent":
            answer = run_agent(body.question, searcher, llm)
        else:
            rewrite = body.mode == "rag_rewrite"
            answer = answer_question(body.question, searcher, llm, rewrite=rewrite)
    except openai.OpenAIError as error:
        logger.exception("LLM call failed")
        raise HTTPException(502, "The LLM provider returned an error") from error
    conversation_id = request.app.state.monitor.log_conversation(
        question=body.question,
        answer=answer.text,
        mode=body.mode,
        model=llm.model,
        usage=llm.usage,
        seconds=time.perf_counter() - started,
    )
    return AskResponse(
        conversation_id=conversation_id,
        answer=answer.text,
        sources=[Source(**{k: d[k] for k in Source.model_fields}) for d in answer.sources],
    )


@app.post("/feedback", status_code=204)
def feedback(body: FeedbackRequest, request: Request) -> None:
    try:
        request.app.state.monitor.log_feedback(body.conversation_id, body.score)
    except UnknownConversation as error:
        raise HTTPException(404, "Unknown conversation_id") from error


@app.post("/ingest")
def ingest(request: Request, x_ingest_token: Annotated[str, Header()] = "") -> dict:
    """Reload the knowledge base. Called on a schedule by Kestra."""
    settings = get_settings()
    if not settings.ingest_token or not secrets.compare_digest(
        x_ingest_token.encode(), settings.ingest_token.encode()
    ):
        raise HTTPException(403, "Invalid ingest token")
    from ragapp.ingest import run_ingestion

    count = run_ingestion(settings)
    request.app.state.searcher = load_searcher(settings)
    return {"documents": count}
