
import httpx
from bs4 import BeautifulSoup
import asyncio

HEADERS = {
    "User-Agent": "WarframeRAG/0.1 (personal research project)"
}

async def fetch_wiki_page(title: str):
    url = "https://wiki.warframe.com/w/" + title.replace(" ", "_")

    async with httpx.AsyncClient(
        headers=HEADERS,
        follow_redirects=True,
        timeout=30
    ) as client:

        response = await client.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove irrelevant page elements
        for element in soup.select(
            "script, style, nav, footer, header, .mw-editsection"
        ):
            element.decompose()

        content = soup.select_one(
            "#mw-content-text"
        )

        if content is None:
            raise ValueError("Wiki article content not found")

        return content.get_text(
            separator="\n",
            strip=True
        )


async def main():
    content = await fetch_wiki_page("Wisp_Prime")

    print(content[:5000])


if __name__ == "__main__":
    asyncio.run(main())
