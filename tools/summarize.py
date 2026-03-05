import httpx
from anthropic import Anthropic

client = Anthropic()
_MAX_CHARS = 8000  # truncate fetched content before sending to LLM


async def summarize_url(url: str) -> str:
    """Fetch a URL and return a concise summary using Claude."""
    async with httpx.AsyncClient(timeout=15, follow_redirects=True) as http:
        response = await http.get(url)
        response.raise_for_status()
        raw_text = response.text[:_MAX_CHARS]

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[
            {
                "role": "user",
                "content": (
                    f"Summarize the following web page content in 3-5 concise bullet points.\n\n"
                    f"URL: {url}\n\n"
                    f"Content:\n{raw_text}"
                ),
            }
        ],
    )
    return message.content[0].text
