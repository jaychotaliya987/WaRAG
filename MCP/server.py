
import json
from pathlib import Path
from typing import Optional

from fastmcp import FastMCP

mcp = FastMCP("WaRAG - Warframe Assistant")

# Locate the JSON file relative to this Python file
DATA_FILE = Path(__file__).resolve().parents[1] / "Data" / "items.json"


def load_items():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"WFCD data file not found: {DATA_FILE}"
        )

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Load data once when the server starts
ITEMS = load_items()


@mcp.tool()
def search_items(query: str, limit: int = 10) -> list:
    """Search Warframe items by name."""

    query = query.lower().strip()

    if not query:
        return []

    results = [
        item for item in ITEMS
        if query in item.get("name", "").lower()
    ]

    return results[:max(1, min(limit, 50))]


@mcp.tool()
def get_item_details(item_name: str) -> dict:
    """Get complete structured information about a Warframe item."""

    for item in ITEMS:
        if item.get("name", "").lower() == item_name.lower():
            return item

    return {
        "error": f"Item not found: {item_name}"
    }


@mcp.tool()
def search_warframes(query: str = "") -> list:
    """Search for Warframes by name."""

    results = []

    for item in ITEMS:
        if item.get("category") != "Warframes":
            continue

        name = item.get("name", "")

        if query.lower() in name.lower():
            results.append({
                "name": name,
                "description": item.get("description"),
                "type": item.get("type")
            })

    return results[:30]


if __name__ == "__main__":
    mcp.run()
