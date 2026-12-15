import json
import os
import re

import psycopg
from psycopg.rows import dict_row
from mcp.server.mcpserver import MCPServer

DATABASE_URL = os.environ.get(
    "DATABASE_URL", "postgressql://app:app_pw@localhost:5432/enterprise"
)

MAX_ROWS = 50

mcp = MCPServer("postgres_mcp", host = "127.0.0.1", port = 8001)

def _connect() -> psycopg.Connection:
    conn = psycopg.connect(DATABASE_URL, row_factory = dict_row)
    conn.read_only = True
    return conn

def _validate_select(sql: str) -> str:
    cleaned = sql.strip().rstrip(";")
    if ";" in cleaned:
        raise ValueError("Only a single statement is allowed.")
    if not re.match(r"^(select|with)\b", cleaned, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed.")
    return cleaned

@mcp.tool()
def list_tables()->str:
    "List all tables in the public schema"
    with _connect() as conn:
        rows = conn.execute(
            "SELECT table_name FROM information_schema.tables"
            "WHERE table_schema = 'public' ORDER BY table_name"
        ).fetchall()

    return json.dump([r["table_name"] for r in rows])

@mcp.tool()
def describe_table(table_name: str) -> str:
    """Return the column names and types of a table."""
    with _connect() as conn:
        rows = conn.execute(
            "SELECT column_name, data_type FROM information_schema.columns"
            "WHERE table_schema = 'public' AND table_name = %s "
            "ORDER BY ordinal_position",
            (table_name,),
        ).fetchall()
    if not rows:
        return json.dumps({"error":f"Table '{table_name}' not found"})
    return json.dumps(rows)


@mcp.tool()
def run_select_query(sql:str) -> str:
    """Run a read-only select query and return up to 50 rows as JSON"""
    try:
        cleaned = _validate_select(sql)
        with _connect() as conn:
            conn.execute("SET statement_timeout = 5000")
            rows = conn.execute(cleaned).fetchmany(MAX_ROWS)
        return json.dumps(rows, default=str)
    except Exception as e:
        # return the error as text so the llm can fix its query
        return json.dumps({"error":str(e)})

if __name__ == "__main__":
    mcp.run(transport = "streamable-http")

# run the server - python -m enterprise-ai-agent-platform.mcp_servers.postgres_server
