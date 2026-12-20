import time

import anthropic
from dotenv import load_dotenv

from llm.first_call import SYSTEM, text_of

QUESTION = "Give me a one-week plan to prepare for a 100 km ride."
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
}


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    price_in, price_out = PRICES[model]
    return (input_tokens * price_in + output_tokens * price_out) / 1_000_000


def cheapest(input_tokens: int, output_tokens: int) -> str:
    return min(PRICES, key=lambda model: cost(model, input_tokens, output_tokens))


def main() -> None:
    load_dotenv()
    client = anthropic.Anthropic()
    for model in PRICES:
        start = time.perf_counter()
        message = client.messages.create(
            model=model,
            max_tokens=1000,
            system=SYSTEM,
            messages=[{"role": "user", "content": QUESTION}],
        )
        seconds = time.perf_counter() - start
        usage = message.usage
        dollars = cost(model, usage.input_tokens, usage.output_tokens)
        print(f"--- {model}: {seconds:.1f} s, {usage.output_tokens} tokens out")
        print(f"    cost: {dollars:.5f} USD")
        print(text_of(message))


if __name__ == "__main__":
    main()
