from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StreamableHTTPConnectionParams

from enterprise_ai.sub_agents.database.prompt import DATABASE_AGENT_INSTRUCTIONS


def build_database_agent(model:str) -> LlmAgent:
    db_toolset = MCPToolset(
        connection_params = StreamableHTTPConnectionParams(
            url = "http://127.0.0.1:8001/mcp"
        )
    )

    return LlmAgent(
        name = "database_agent",
        model = model,
        description = (
            "Answer questions that need structured company data from postgresql,"
            "such as project status, owners, due dates and customer complaints."
        ),
        instruction = DATABASE_AGENT_INSTRUCTIONS,
        tools = [db_toolset],
        output_key = "db_result"
    )