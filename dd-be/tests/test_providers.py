import pytest

from app.providers.registry import ProviderNotRegisteredError, ProviderRegistry


def test_provider_registries_are_independent() -> None:
    registry = ProviderRegistry()
    stub = object()
    registry.register_llm("custom-llm", lambda: stub)
    assert registry.llm("custom-llm") is stub
    with pytest.raises(ProviderNotRegisteredError):
        registry.embedding("custom-llm")
