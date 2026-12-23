
import asyncio
import httpx
from pathlib import Path

WIKI_URL = "https://wiki.warframe.com/w/Wisp/Prime"

OUTPUT_DIR = Path("Data/Wiki/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

async def fetch_page(url: str):
    headers = {
        "User-Agent": "WaRAG/0.1 (personal research project)"
    }

    async with httpx.AsyncClient(
        follow_redirects=True,
        timeout=30
    ) as client:
        response = await client.get(url, headers=headers)
        response.raise_for_status()

        return response.text, str(response.url)


async def main():
    html, final_url = await fetch_page(WIKI_URL)

    output_file = OUTPUT_DIR / "wisp_prime.html"
    output_file.write_text(html, encoding="utf-8")

    print("Page retrieved successfully.")
    print("Final URL:", final_url)
    print("HTML characters:", len(html))
    print("Saved to:", output_file)


if __name__ == "__main__":
    asyncio.run(main())
