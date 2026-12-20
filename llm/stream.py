import anthropic
from anthropic.types import Message
from dotenv import load_dotenv

from llm.first_call import MODEL, SYSTEM


def stream_answer(client: anthropic.Anthropic, question: str) -> Message:
    with client.messages.stream(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM,
        messages=[{"role": "user", "content": question}],
    ) as stream:
        counter = 0
        for text in stream.text_stream:
            print(text, end="", flush=True)
            counter += 1
        print()
        print(f"Received {counter} chunks of text.")
        return stream.get_final_message()


def main() -> None:
    load_dotenv()
    client = anthropic.Anthropic()
    message = stream_answer(client, "Describe a good warm-up before a hard ride.")
    usage = message.usage
    print(f"Tokens in: {usage.input_tokens}, out: {usage.output_tokens}")


if __name__ == "__main__":
    main()
