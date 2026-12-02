"""Vendor-neutral contracts. Concrete adapters are intentionally out of scope in milestone 1."""

from collections.abc import AsyncIterator, Sequence
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


@dataclass(frozen=True)
class GenerationRequest:
    model: str
    messages: Sequence[ChatMessage]
    temperature: float | None = None


@dataclass(frozen=True)
class GenerationResponse:
    text: str
    provider: str
    model: str
    input_tokens: int | None = None
    output_tokens: int | None = None


class LLMProvider(Protocol):
    async def generate(self, request: GenerationRequest) -> GenerationResponse: ...

    def stream(self, request: GenerationRequest) -> AsyncIterator[str]: ...


class EmbeddingProvider(Protocol):
    async def embed(self, texts: Sequence[str], *, model: str) -> list[list[float]]: ...
