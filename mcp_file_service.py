# mcp_file_service.py
"""
MCP File Service - Provides CRUD operations for a CSV-based inventory system.
Exposes tools via MCP protocol for natural language interaction.
"""

import csv
import uuid
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("File Service")

# Define CSV file path - use absolute path
FILE = Path("/Users/paviprathiraja/Documents/Pavi/AI/MCP/mcp-Claude_test/demo.csv")

def _ensure() -> None:
    """Ensure the CSV file exists with proper headers."""
    if not FILE.exists():
        FILE.write_text("id,name,qty\n", encoding="utf-8")

@mcp.tool()
def read_csv() -> list[dict]:
    """Read all records from the CSV file."""
    _ensure()
    with FILE.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

@mcp.tool()
def add_row(name: str, qty: int) -> dict:
    """Add a new product to the inventory."""
    _ensure()
    row = {"id": uuid.uuid4().hex[:6], "name": name, "qty": str(qty)}
    with FILE.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=row.keys()).writerow(row)
    return row

@mcp.tool()
def update_qty(row_id: str, qty: int) -> str:
    """Update quantity of a product by its ID."""
    _ensure()
    rows = read_csv()
    updated = False
    
    for r in rows:
        if r["id"] == row_id:
            r["qty"] = str(qty)
            updated = True
            break
    
    if not updated:
        return f"Row with id {row_id} not found"
    
    with FILE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "qty"])
        w.writeheader()
        w.writerows(rows)
    
    return "ok"

@mcp.tool()
def delete_row(row_id: str) -> str:
    """Delete a product by its ID."""
    _ensure()
    rows = [r for r in read_csv() if r["id"] != row_id]
    
    with FILE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "qty"])
        w.writeheader()
        w.writerows(rows)
    
    return "ok"

@mcp.tool()
def update_qty_by_name(name: str, additional_qty: int) -> str:
    """Add quantity to a product by its name."""
    _ensure()
    rows = read_csv()
    updated = False
    
    for r in rows:
        if r["name"].lower() == name.lower():
            current_qty = int(r["qty"])
            r["qty"] = str(current_qty + additional_qty)
            updated = True
            break
    
    if not updated:
        return f"Product with name '{name}' not found"
    
    with FILE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "qty"])
        w.writeheader()
        w.writerows(rows)
    
    return f"Added {additional_qty} to {name}"

if __name__ == "__main__":
    # Start the MCP server
    mcp.run(transport="stdio")  # Use stdio for Claude Desktop