***

# MCP File Service — Claude Integration

This project demonstrates how to connect **Anthropic Claude Desktop** to a custom **MCP (Model Context Protocol)** tool that performs CRUD operations on a CSV-based inventory system.
The MCP layer allows Claude to interact with your local inventory via natural language - reading, adding, updating, and deleting rows in a structured CSV file.

***

## 📦 Features

- Exposes CRUD operations through the MCP protocol  
- Uses a simple CSV file for persistent storage  
- Integrates directly with Claude Desktop via `stdio` transport  
- Implemented with `fastmcp` for quick setup and async support  

***

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Pavi-NP/test-mcp-Claude.git

```

### 2. Create and activate a virtual environment (recommended)

```bash
/opt/homebrew/bin/python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install mcp fastmcp
```

You can verify the installation:

```bash
pip list | grep mcp
```

***

## 🧠 Claude Configuration

To allow **Claude Desktop** to connect to your MCP service, update your configuration file to include the MCP server command:

```json
{
  "mcpServers": {
    "file-service": {
      "command": "Your file path",
      "args": [
        "Your file path"
      ]
    }
  }
}
```

After editing the config:

1. Quit Claude completely (`Cmd+Q` on macOS).  
2. Wait a few seconds.  
3. Reopen Claude Desktop.  
4. Confirm the connection on Connectors (for MCP Tools).

***

## 🚀 Running the MCP Server Manually

To test the service outside Claude, simply run:

```bash
python mcp_file_service.py
```

Press **Ctrl+C** to stop the server.

***

## 🧩 Available Tools

| Tool Name | Description |
|------------|-------------|
| `read_csv()` | Reads all records from the inventory file |
| `add_row(name, qty)` | Adds a new product with a unique ID |
| `update_qty(row_id, qty)` | Updates quantity of an item by ID |
| `delete_row(row_id)` | Deletes a product by ID |
| `update_qty_by_name(name, additional_qty)` | Adds quantity by product name |

Example CSV format (`demo.csv`):

```csv
id,name,qty
921ub7,USB,37
531wm2, wireless mouse, 150
749mk7, Mechanical Keyboard, 45
642uc9, USB-C, 85
104ls3, Laptop Stand, 46
409HD1, HDMI Cable, 30
```

***

## 🧰 File Paths

By default, the inventory file is set to:

```
<File Path>
```

You can change this path in the `FILE` constant inside `mcp_file_service.py`.

***

## 🧠 How It Works

`mcp_file_service.py` registers each CRUD operation as an MCP tool via the `@mcp.tool()` decorator in `fastmcp`.  
Claude accesses these tools through the MCP layer using natural language queries like:

> “Show me all products with their quantities.”
> <img width="715" height="705" alt="Screenshot 2026-02-19 at 12 03 30 pm" src="https://github.com/user-attachments/assets/f297f1ee-acfc-4afa-9cae-5cf862cd86fa" />

> “How many USBs in total?”
> <img width="582" height="343" alt="Screenshot 2026-02-19 at 12 06 52 pm" src="https://github.com/user-attachments/assets/646c4805-ad20-4c32-a6ea-dbb912fe28bc" />

The MCP runtime translates those into calls to your Python functions behind the scenes.

***

