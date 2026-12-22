import logging

log = logging.getLogger(__name__)


QUESTION = "Give me a one-week plan to prepare for a 100 km ride."
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
}


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    if model not in PRICES:
        log.warning("no price for %s, cost set to 0", model)
        return 0.0
    price_in, price_out = PRICES[model]
    return (input_tokens * price_in + output_tokens * price_out) / 1_000_000


def cheapest(input_tokens: int, output_tokens: int) -> str:
    return min(PRICES, key=lambda model: cost(model, input_tokens, output_tokens))
