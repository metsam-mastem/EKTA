from dataclasses import dataclass

import pytest

from ekta_runtime.model_gateway import (
    ModelGateway,
    ModelRequest,
    ModelResponse,
    NoEligibleProvider,
    ProviderUnavailable,
)


@dataclass
class FakeAdapter:
    provider_id: str
    locality: str
    capabilities: frozenset[str]
    failure: Exception | None = None

    def complete(self, request):
        if self.failure:
            raise self.failure
        return ModelResponse(
            request_id=request.request_id,
            provider_id=self.provider_id,
            model_id="fake-model",
            output={"text": "ok"},
        )


def request(**kwargs):
    return ModelRequest(
        request_id="req-1",
        messages=({"role": "user", "content": "test"},),
        **kwargs,
    )


def test_local_only_never_selects_remote_even_when_enabled():
    gateway = ModelGateway(
        [FakeAdapter("cloud", "remote", frozenset({"text_generation"}))],
        remote_access_enabled=True,
    )
    with pytest.raises(NoEligibleProvider):
        gateway.complete(request(locality="local_only"))


def test_remote_is_disabled_by_default():
    gateway = ModelGateway([
        FakeAdapter("cloud", "remote", frozenset({"text_generation"}))
    ])
    with pytest.raises(NoEligibleProvider):
        gateway.complete(request(locality="remote_allowed"))


def test_prefer_local_orders_local_before_remote():
    local = FakeAdapter("local", "local", frozenset({"text_generation"}))
    remote = FakeAdapter("cloud", "remote", frozenset({"text_generation"}))
    gateway = ModelGateway([remote, local], remote_access_enabled=True)
    assert gateway.eligible_providers(request(locality="prefer_local")) == ["local", "cloud"]


def test_retryable_local_failure_can_fall_back_to_remote_only_when_enabled():
    local = FakeAdapter(
        "local", "local", frozenset({"text_generation"}),
        ProviderUnavailable("busy", retryable=True),
    )
    remote = FakeAdapter("cloud", "remote", frozenset({"text_generation"}))
    gateway = ModelGateway([local, remote], remote_access_enabled=True)
    response = gateway.complete(request(locality="prefer_local"))
    assert response.provider_id == "cloud"


def test_non_retryable_failure_does_not_fall_back():
    local = FakeAdapter(
        "local", "local", frozenset({"text_generation"}),
        ProviderUnavailable("invalid request", retryable=False),
    )
    remote = FakeAdapter("cloud", "remote", frozenset({"text_generation"}))
    gateway = ModelGateway([local, remote], remote_access_enabled=True)
    with pytest.raises(ProviderUnavailable):
        gateway.complete(request(locality="prefer_local"))


def test_capability_filtering():
    adapter = FakeAdapter("embed", "local", frozenset({"embeddings"}))
    gateway = ModelGateway([adapter])
    with pytest.raises(NoEligibleProvider):
        gateway.complete(request(capability="text_generation"))


def test_provider_hint_is_an_exact_constraint():
    local = FakeAdapter("local", "local", frozenset({"text_generation"}))
    remote = FakeAdapter("cloud", "remote", frozenset({"text_generation"}))
    gateway = ModelGateway([local, remote], remote_access_enabled=True)
    assert gateway.eligible_providers(
        request(locality="prefer_local", provider_hint="cloud")
    ) == ["cloud"]


def test_rejects_response_identity_mismatch():
    class Mismatch(FakeAdapter):
        def complete(self, request):
            return ModelResponse("other", self.provider_id, "fake-model", {})
    gateway = ModelGateway([Mismatch("local", "local", frozenset({"text_generation"}))])
    from ekta_runtime.model_gateway import ModelGatewayError
    with pytest.raises(ModelGatewayError):
        gateway.complete(request())


def test_duplicate_provider_ids_are_rejected():
    adapter = FakeAdapter("same", "local", frozenset({"text_generation"}))
    with pytest.raises(ValueError):
        ModelGateway([adapter, adapter])
