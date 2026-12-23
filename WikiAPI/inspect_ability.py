
from pathlib import Path
from bs4 import BeautifulSoup

html = Path("Data/wiki/raw/wisp_prime.html").read_text(
    encoding="utf-8"
)

soup = BeautifulSoup(html, "html.parser")
content = soup.select_one("#mw-content-text .mw-parser-output")

ability_names = [
    "Reservoirs",
    "Wil-O-Wisp",
    "Breach Surge",
    "Sol Gate"
]

for name in ability_names:
    print(f"\n{'=' * 60}")
    print("ABILITY:", name)

    links = content.find_all(
        "a",
        string=lambda text: text and name.lower() in text.lower()
    )

    for link in links:
        print("\nLink text:", link.get_text(" ", strip=True))
        print("URL:", link.get("href"))

        parent = link.parent
        print("Parent HTML:")
        print(parent.prettify()[:3000])
