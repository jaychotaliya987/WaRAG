
from bs4 import BeautifulSoup
import re


def clean_wiki_html(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")

    # Remove unwanted elements
    unwanted = [
        "script",
        "style",
        "nav",
        "footer",
        "header",
        "aside",
        "form",
        "button",
        "svg",
        "noscript"
    ]

    for tag in soup.find_all(unwanted):
        tag.decompose()

    # article
    content = soup.select_one("#mw-content-text")

    if content is None:
        content = soup.body

    if content is None:
        raise ValueError("Could not find article content")

    # Remove unwanted wiki-specific elements
    unwanted_classes = [
        "mw-editsection",
        "navbox",
        "toc",
        "catlinks",
        "metadata",
        "ambox",
        "mw-indicators",
        "reference",
        "reflist",
        "gallery",
        "thumb",
        "mw-jump-link"
    ]

    for class_name in unwanted_classes:
        for element in content.select(f".{class_name}"):
            element.decompose()

    # Convert content into readable text
    lines = []

    for element in content.find_all(
        ["h1", "h2", "h3", "h4", "p", "li", "tr"]
    ):

        if element.name.startswith("h"):
            text = "\n## " + element.get_text(" ", strip=True)

        elif element.name == "li":
            text = "- " + element.get_text(" ", strip=True)

        elif element.name == "tr":
            cells = element.find_all(["th", "td"])
            text = " | ".join(
                cell.get_text(" ", strip=True)
                for cell in cells
            )

        else:
            text = element.get_text(" ", strip=True)

        if text.strip():
            lines.append(text)

    # Remove duplicate whitespace
    cleaned = "\n".join(lines)

    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)

    return cleaned.strip()


import re

def clean_wiki_text(text: str) -> str:
    # Normalize whitespace
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)

    # Remove navigation text before the actual article
    start_marker = "Wisp Prime Description"
    if start_marker in text:
        text = text[text.index(start_marker):]

    # Remove maintenance and editing notices
    text = re.sub(r"📝.*", "", text)

    # Remove page footer
    footer = 'Retrieved from "'
    if footer in text:
        text = text[:text.index(footer)]

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()

if __name__ == "__main__":
    with open("raw.html", "r", encoding="utf-8") as file:
        html = file.read()

    cleaned = clean_wiki_html(html)

    with open("cleaned.txt", "w", encoding="utf-8") as file:
        file.write(cleaned)

    print(cleaned[:5000])
