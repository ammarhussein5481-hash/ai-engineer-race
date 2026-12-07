import anthropic
from anthropic.types import Message
from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"
SYSTEM = "You are a cycling coach. Answer in two short sentences."


def text_of(message: Message) -> str:
    return "".join(block.text for block in message.content if block.type == "text")


def ask(client: anthropic.Anthropic, question: str) -> Message:
    return client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM,
        messages=[{"role": "user", "content": question}],
    )


def main() -> None:
    load_dotenv()
    client = anthropic.Anthropic()
    message = ask(client, "How should I pace a 100 km ride?")
    print(text_of(message))
    usage = message.usage
    print(f"Tokens in: {usage.input_tokens}, out: {usage.output_tokens}")


if __name__ == "__main__":
    main()
