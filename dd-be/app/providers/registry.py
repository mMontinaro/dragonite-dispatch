"""Registries are independent: generation models and embedding models can differ."""

from collections.abc import Callable

from app.providers.contracts import EmbeddingProvider, LLMProvider


class ProviderNotRegisteredError(LookupError):
    pass


class ProviderRegistry:
    def __init__(self) -> None:
        self._llm_factories: dict[str, Callable[[], LLMProvider]] = {}
        self._embedding_factories: dict[str, Callable[[], EmbeddingProvider]] = {}

    def register_llm(self, name: str, factory: Callable[[], LLMProvider]) -> None:
        self._llm_factories[name] = factory

    def register_embedding(self, name: str, factory: Callable[[], EmbeddingProvider]) -> None:
        self._embedding_factories[name] = factory

    def llm(self, name: str) -> LLMProvider:
        if name not in self._llm_factories:
            raise ProviderNotRegisteredError(f"LLM provider not registered: {name}")
        return self._llm_factories[name]()

    def embedding(self, name: str) -> EmbeddingProvider:
        if name not in self._embedding_factories:
            raise ProviderNotRegisteredError(f"Embedding provider not registered: {name}")
        return self._embedding_factories[name]()


registry = ProviderRegistry()
