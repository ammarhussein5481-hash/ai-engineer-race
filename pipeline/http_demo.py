r = httpx.get('https://api.github.com/repos/astral-sh/uv'
timeout=10)
r.raise_for_status()
