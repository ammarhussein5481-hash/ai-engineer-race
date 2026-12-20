import json
from collections.abc import Callable

import anthropic
import httpx2
import pytest
from anthropic.types import MessageParam

from llm.chat import reply
from llm.compare import cheapest, cost
from llm.control import ask_with
from llm.first_call import ask, text_of

bodies: list[dict[str, object]] = []


def recording_api(request: httpx2.Request) -> httpx2.Response:
    bodies.append(json.loads(request.content))
    return httpx2.Response(200, json=REPLY)


def test_reply_sends_the_whole_conversation() -> None:
    bodies.clear()
    conversation: list[MessageParam] = [
        {"role": "user", "content": "My name is Ammar."},
        {"role": "assistant", "content": "Hello Ammar."},
        {"role": "user", "content": "What is my name?"},
    ]
    reply(client_for(recording_api), conversation)
    assert bodies[0]["messages"] == conversation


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


def cut_off_api(request: httpx2.Request) -> httpx2.Response:
    return httpx2.Response(200, json={**REPLY, "stop_reason": "max_tokens"})


def test_stop_reason_shows_a_cut_off_reply() -> None:
    client = client_for(cut_off_api)
    message = ask_with(client, "Be brief.", "Any question", max_tokens=40)
    assert message.stop_reason == "max_tokens"


def test_cost_of_a_million_tokens_each_way() -> None:
    assert cost("claude-haiku-5-5", 1_000_000, 1_000_000) == pytest.approx(0.60)


def test_cheapest_model() -> None:
    assert cheapest(1000, 1000) == "claude-haiku-5-5"
