from collections.abc import Callable

import anthropic
import httpx2

from llm.first_call import ask, text_of

Handler = Callable[[httpx2.Request], httpx2.Response]

REPLY = {
    "id": "msg_test",
    "type": "message",
    "role": "assistant",
    "model": "claude-haiku-5-5",
    "content": [{"type": "text", "text": "Start easy."}],
    "stop_reason": "end_turn",
    "stop_sequence": None,
    "usage": {"input_tokens": 20, "output_tokens": 4},
}


def fake_api(request: httpx2.Request) -> httpx2.Response:
    return httpx2.Response(200, json=REPLY)


def client_for(handler: Handler) -> anthropic.Anthropic:
    http_client = httpx2.Client(transport=httpx2.MockTransport(handler))
    return anthropic.Anthropic(api_key="test", http_client=http_client)


def test_ask_returns_the_text() -> None:
    message = ask(client_for(fake_api), "Any question")
    assert text_of(message) == "Start easy."
    assert message.usage.output_tokens == 4
