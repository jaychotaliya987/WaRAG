
import asyncio

from RawHTML import fetch_wiki_page
from wikicleaner import clean_wiki_html
from wikicleaner import clean_wiki_text


async def main():

    # STEP 1: Retrieve raw HTML
    raw_html = await fetch_wiki_page("Coda_Bassocyst")

    print("HTML retrieved successfully!")

    # STEP 2: Clean the HTML
    cleaned_text = clean_wiki_text(raw_html)

    print("HTML cleaned successfully!")

    # STEP 3: Save cleaned text
    with open(
        "wisp_prime.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(cleaned_text)

    print("Saved successfully!")
    print(cleaned_text[:2000])


if __name__ == "__main__":
    asyncio.run(main())
