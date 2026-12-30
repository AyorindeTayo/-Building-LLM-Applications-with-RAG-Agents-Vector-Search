"""Thin wrapper around the OpenAI SDK that also counts tokens, cost and latency."""

import time
from dataclasses import dataclass, field

from openai import OpenAI
from pydantic import BaseModel

from ragapp.config import Settings


def make_client(settings: Settings) -> OpenAI:
    client = OpenAI(api_key=settings.openai_api_key, base_url=settings.llm_base_url)
    if settings.langsmith_tracing:
        from langsmith.wrappers import wrap_openai

        client = wrap_openai(client)
    return client


@dataclass
class Usage:
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    seconds: float = 0.0


@dataclass
class LLM:
    client: OpenAI
    model: str
    input_price: float = 0.0
    output_price: float = 0.0
    usage: Usage = field(default_factory=Usage)

    @classmethod
    def from_settings(cls, settings: Settings) -> "LLM":
        return cls(
            client=make_client(settings),
            model=settings.llm_model,
            input_price=settings.llm_input_price,
            output_price=settings.llm_output_price,
        )

    def _record(self, response, started: float) -> None:
        self.usage.seconds += time.perf_counter() - started
        if response.usage:
            tokens_in, tokens_out = response.usage.input_tokens, response.usage.output_tokens
            self.usage.input_tokens += tokens_in
            self.usage.output_tokens += tokens_out
            self.usage.cost_usd += (
                tokens_in * self.input_price + tokens_out * self.output_price
            ) / 1_000_000

    def respond(self, input, instructions: str, tools: list[dict] | None = None):
        started = time.perf_counter()
        extra = {"tools": tools} if tools else {}
        response = self.client.responses.create(
            model=self.model, instructions=instructions, input=input, **extra
        )
        self._record(response, started)
        return response

    def parse[T: BaseModel](self, input, instructions: str, schema: type[T]) -> T:
        """Structured output: the reply is validated against a Pydantic model."""
        started = time.perf_counter()
        response = self.client.responses.parse(
            model=self.model, instructions=instructions, input=input, text_format=schema
        )
        self._record(response, started)
        if response.output_parsed is None:
            raise ValueError("The model did not return the requested structure")
        return response.output_parsed
