import anthropic
from anthropic.types import Message
from dotenv import load_dotenv

from llm.first_call import MODEL, text_of

QUESTION = "How should I train for my first 100 km ride?"
STYLES = {
    "coach": "You are a friendly cycling coach. Answer in two short sentences.",
    "table": "Answer with three lines only. Each line: week number, then one action.",
    "arabic": "You are a friendly cycling coach. Answer in Arabic, in two short sentences.",
}
CLASSIFY = (
    "Classify the ride the user describes. "
    "Reply with exactly one lowercase word: easy, steady, or hard. "
    "No punctuation and no other words."
)


def ask_with(
    client: anthropic.Anthropic, system: str, question: str, max_tokens: int
) -> Message:
    return client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": question}],
    )


def main() -> None:
    load_dotenv()
    client = anthropic.Anthropic()
    for name, system in STYLES.items():
        message = ask_with(client, system, QUESTION, max_tokens=1000)
        print(f"--- {name} (stop reason: {message.stop_reason})")
        print(text_of(message))

    long_question = "Explain interval training for cyclists in detail."
    short = ask_with(client, STYLES["coach"], long_question, max_tokens=40)
    print(f"--- cut off (stop reason: {short.stop_reason})")
    print(text_of(short) or "(no text arrived before the limit)")

    ride_question = (
        "My max heart rate is 190 bpm. "
        "I rode 100 km at an average of 160 bpm. How hard was it?"
    )
    ride_message = ask_with(client, CLASSIFY, ride_question, max_tokens=1000)
    label = text_of(ride_message).strip().lower()
    print(f"--- ride label (stop reason: {ride_message.stop_reason})")
    if label in {"easy", "steady", "hard"}:
        print(label)
    else:
        print(f"Unexpected answer: {label!r}")


if __name__ == "__main__":
    main()
