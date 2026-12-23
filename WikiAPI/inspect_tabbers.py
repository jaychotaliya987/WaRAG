
from pathlib import Path
from bs4 import BeautifulSoup

html = Path("Data/wiki/raw/wisp_prime.html").read_text(
    encoding="utf-8"
)

soup = BeautifulSoup(html, "html.parser")

content = soup.select_one("#mw-content-text .mw-parser-output")

# Find every tabber container
tabbers = content.select(".tabber")

print("TOTAL TABBER CONTAINERS:", len(tabbers))

for index, tabber in enumerate(tabbers, start=1):
    print("\n" + "=" * 70)
    print("TABBER:", index)

    # Show direct tab children
    for tab in tabber.select(":scope > .tabbertab"):
        print("TAB:", tab.get("data-title"))
        print("HASH:", tab.get("data-hash"))

        # Check for nested tabbers
        nested = tab.select(".tabber")

        if nested:
            print("NESTED TABBERS:", len(nested))

            for nested_tabber in nested:
                for nested_tab in nested_tabber.select(
                    ":scope > .tabbertab"
                ):
                    print(
                        "   NESTED TAB:",
                        nested_tab.get("data-title")
                    )
