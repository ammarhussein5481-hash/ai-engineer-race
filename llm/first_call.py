
import anthropic
from anthropic.types import Message
from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"
SYSTEM = "أنت مدرب دراجات هوائية. أجب في جملتين قصيرتين."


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
    message = ask(client, "كيف يجب أن أوزّع جهدي في جولة لمسافة 100 كم؟")
    print(text_of(message))
    usage = message.usage
    print(f"Tokens in: {usage.input_tokens}, out: {usage.output_tokens}")
    print(f"The total tokens used are: {usage.input_tokens + usage.output_tokens}")


if __name__ == "__main__":
    main()
