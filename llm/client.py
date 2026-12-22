import anthropic
from pydantic import BaseModel

from llm.pricing import cost


class Reply(BaseModel):
    text: str
    stop_reason: str | None
    input_tokens: int
    output_tokens: int
    cost: float


def complete(
    client: anthropic.Anthropic,
    model: str,
    system: str,
    question: str,
    max_tokens: int = 1000,
) -> Reply:
    message = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": question}],
    )
    text = "".join(block.text for block in message.content if block.type == "text")
    return Reply(
        text=text,
        stop_reason=message.stop_reason,
        input_tokens=message.usage.input_tokens,
        output_tokens=message.usage.output_tokens,
        cost=cost(model, message.usage.input_tokens, message.usage.output_tokens),
    )
