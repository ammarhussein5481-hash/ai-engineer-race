import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()
try:
    client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=50,
        messages=[{"role": "user", "content": "Say hello."}],
    )
    print("It worked.")
except anthropic.RateLimitError as err:
    print("Body:", err.body)
    print("Retry after:", err.response.headers.get("retry-after"))
