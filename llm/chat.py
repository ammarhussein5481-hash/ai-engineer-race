import anthropic
from anthropic.types import Message, MessageParam
from dotenv import load_dotenv

from llm.first_call import MODEL, SYSTEM, text_of


def reply(client: anthropic.Anthropic, history: list[MessageParam]) -> Message:
    return client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM,
        messages=history,
    )


def main() -> None:
    load_dotenv()
    sumoftokens = 0
    client = anthropic.Anthropic()
    history: list[MessageParam] = []
    print("Ask the coach anything. Press Enter on an empty line to stop.")
    while True:
        question = input("You: ").strip()
        if not question:
            break
        history.append({"role": "user", "content": question})
        message = reply(client, history)
        answer = text_of(message)
        history.append({"role": "assistant", "content": answer})
        print(f"Coach: {answer}")
        sumoftokens += message.usage.input_tokens + message.usage.output_tokens
        print(f"  [{message.usage.input_tokens} tokens sent]")

    print(f"Total tokens used: {sumoftokens}")


if __name__ == "__main__":
    main()
