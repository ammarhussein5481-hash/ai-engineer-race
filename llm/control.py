import anthropic
from anthropic.types import Message
from dotenv import load_dotenv

from llm.first_call import MODEL, text_of

QUESTION = "How should I train for my first 100 km ride?"
STYLES = {
    "coach": "You are a friendly cycling coach. Answer in two short sentences.",
    "table": "Answer with three lines only. Each line: week number, then one action.",
    "Arabic": "You are a friendly cycling coach. Answer in two short sentences.in Arabic."
}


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


if __name__ == "__main__":
    main()
