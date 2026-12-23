
from bs4 import BeautifulSoup
from pathlib import Path

HTML_FILE = Path("Data/Wiki/raw/wisp_prime.html")

html = HTML_FILE.read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

print("\nPAGE TITLE:")
print(soup.title.get_text(" ", strip=True) if soup.title else "Not found")

print("\nHEADINGS:")
for heading in soup.find_all(["h1", "h2", "h3"]):
    print(
        heading.name,
        heading.get("id"),
        heading.get_text(" ", strip=True)
    )

print("\nCONTENT CONTAINERS:")
for element in soup.find_all(
    ["main", "article", "div"],
    limit=30
):
    element_id = element.get("id")
    classes = element.get("class", [])

    if element_id or classes:
        print(
            element.name,
            "ID:", element_id,
            "CLASSES:", classes
        )
