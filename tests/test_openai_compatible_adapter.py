from dataclasses import dataclass, field

import pytest

from ekta_runtime.model_gateway import ModelGateway, ModelRequest, ModelResponse, ProviderUnavailable, NoEligibleProvider
from ekta_runtime.openai_compatible_adapter import OpenAICompatibleAdapter


@dataclass
class FakeTransport:
    response: dict = field(default_factory=lambda: {
        "model": "test-model",
        "choices": [{"message": {"role": "assistant", "content": "hello"}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 3, "completion_tokens": 2, "total_tokens": 5},
    })
    error: Exception | None = None
    calls: list = field(default_factory=list)

    def post_json(self, url, payload, *, headers, timeout_seconds):
        self.calls.append((url, payload, headers, timeout_seconds))
        if self.error:
            raise self.error
        return self.response


def req(**kwargs):
    return ModelRequest(
        request_id="req-2",
        messages=({"role": "user", "content": "hello"},),
        locality="local_only",
        **kwargs,
    )


def adapter(transport, **kwargs):
    return OpenAICompatibleAdapter(
        provider_id="local-openai-compatible",
        model_id="test-model",
        base_url="http://127.0.0.1:11434/v1",
        locality="local",
        transport=transport,
        **kwargs,
    )


def test_success_maps_chat_completion_and_usage():
    transport = FakeTransport()
    result = adapter(transport).complete(req())
    assert result == ModelResponse(
        "req-2", "local-openai-compatible", "test-model", "hello",
        "stop", {"prompt_tokens": 3, "completion_tokens": 2, "total_tokens": 5},
    )
    assert transport.calls[0][0].endswith("/chat/completions")


def test_api_key_is_injected_not_discovered_or_logged():
    transport = FakeTransport()
    adapter(transport, api_key="test-secret").complete(req())
    assert transport.calls[0][2]["Authorization"] == "Bearer test-secret"


def test_timeout_becomes_retryable_provider_unavailable():
    transport = FakeTransport(error=TimeoutError("timeout"))
    with pytest.raises(ProviderUnavailable) as error:
        adapter(transport).complete(req())
    assert error.value.retryable is True


def test_invalid_response_is_rejected():
    transport = FakeTransport(response={"unexpected": True})
    from ekta_runtime.model_gateway import ModelGatewayError
    with pytest.raises(ModelGatewayError):
        adapter(transport).complete(req())


def test_gateway_can_invoke_injected_adapter_without_network_client():
    transport = FakeTransport()
    instance = adapter(transport)
    result = ModelGateway([instance]).complete(req())
    assert result.provider_id == "local-openai-compatible"


def test_remote_adapter_is_not_eligible_for_local_only():
    transport = FakeTransport()
    remote = OpenAICompatibleAdapter(
        provider_id="remote", model_id="remote-model",
        base_url="https://example.invalid/v1", locality="remote",
        transport=transport,
    )
    with pytest.raises(NoEligibleProvider):
        ModelGateway([remote], remote_access_enabled=True).complete(req())
    assert transport.calls == []


def test_rejects_non_http_endpoint():
    with pytest.raises(ValueError):
        OpenAICompatibleAdapter(
            provider_id="x", model_id="y", base_url="file:///tmp",
            locality="local", transport=FakeTransport(),
        )
