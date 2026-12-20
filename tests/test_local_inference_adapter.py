from ekta_runtime.inference import InferenceError
from ekta_runtime.local_inference_adapter import LocalInferenceAdapter
from ekta_runtime.model_gateway import ModelGateway, ModelRequest, ModelResponse, ProviderUnavailable


class FakeLocalGateway:
    def __init__(self, result=None, error=None):
        self.result = result or {
            "content": "local response",
            "finish_reason": "stop",
            "usage": {"prompt_tokens": 4, "completion_tokens": 3},
        }
        self.error = error
        self.calls = []

    def chat(self, provider_id, model, messages, *, max_tokens=None, temperature=None):
        self.calls.append((provider_id, model, messages, max_tokens, temperature))
        if self.error:
            raise self.error
        return self.result


def request():
    return ModelRequest(
        request_id="local-1",
        messages=({"role": "user", "content": "hello"},),
        locality="local_only",
    )


def test_reuses_existing_local_inference_gateway():
    existing = FakeLocalGateway()
    adapter = LocalInferenceAdapter(
        provider_id="ollama", model_id="qwen-local", gateway=existing
    )
    response = ModelGateway([adapter]).complete(request())
    assert response == ModelResponse(
        "local-1", "ollama", "qwen-local", "local response", "stop",
        {"prompt_tokens": 4, "completion_tokens": 3},
    )
    assert existing.calls[0][0:2] == ("ollama", "qwen-local")


def test_only_existing_local_provider_ids_are_accepted():
    import pytest
    with pytest.raises(ValueError):
        LocalInferenceAdapter(
            provider_id="cloud", model_id="model", gateway=FakeLocalGateway()
        )


def test_unavailable_local_provider_is_retryable():
    import pytest
    adapter = LocalInferenceAdapter(
        provider_id="llama_cpp", model_id="local-model",
        gateway=FakeLocalGateway(error=InferenceError("offline", status_code=503)),
    )
    with pytest.raises(ProviderUnavailable) as error:
        adapter.complete(request())
    assert error.value.retryable


def test_invalid_local_provider_response_is_not_retryable():
    import pytest
    from ekta_runtime.model_gateway import ModelGatewayError
    adapter = LocalInferenceAdapter(
        provider_id="ollama", model_id="local-model",
        gateway=FakeLocalGateway(error=InferenceError("bad response", status_code=502)),
    )
    with pytest.raises(ModelGatewayError):
        adapter.complete(request())
