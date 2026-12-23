
from pathlib import Path
from bs4 import BeautifulSoup, Tag
import json

HTML_FILE = Path("Data/wiki/raw/wisp_prime.html")
OUTPUT_FILE = Path("Data/wiki/cleaned/wisp_prime.json")

html = HTML_FILE.read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

content = soup.select_one("#mw-content-text .mw-parser-output")

if content is None:
    raise ValueError("Could not find Wiki content.")

# Remove elements that are not useful page content.
for unwanted in content.select(
    ".navbox, .navigation, .mw-editsection, "
    ".toc, .mw-empty-elt, script, style"
):
    unwanted.decompose()

sections = {}
current_section = "Introduction"
sections[current_section] = []

def extract_text(element):
    return element.get_text(" ", strip=True)

# Walk through all descendants in document order.
for element in content.find_all(
    ["h2", "h3", "h4", "p", "table", "ul", "ol"]
):
    # Avoid processing an element inside another
    # paragraph, list, or table that will be processed itself.
    if element.find_parent(["p", "table", "ul", "ol"]):
        continue

    if element.name in ["h2", "h3", "h4"]:
        heading = extract_text(element)

        if heading:
            current_section = heading
            sections.setdefault(current_section, [])

    else:
        text = extract_text(element)

        if text:
            sections[current_section].append(text)

cleaned_sections = {
    name: "\n".join(contents)
    for name, contents in sections.items()
}

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE.write_text(
    json.dumps(cleaned_sections, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

print(f"Extracted {len(cleaned_sections)} sections.")

for name, text in cleaned_sections.items():
    print(f"\n--- {name} ---")
    print(text[:500])
