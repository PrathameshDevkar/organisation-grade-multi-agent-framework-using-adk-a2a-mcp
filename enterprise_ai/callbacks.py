from google.adk.agents.callback_context import CallbackContext
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext

from typing import Any

MAX_HOURLY_RATE = 5000

# 1. Befor Agent Callback
def log_before_agent(callback_context:CallbackContext):
    """
        Execute before the agent starts
        processing a user request.
    """
    print("\n==========Before agent==========")
    print("Agent:", callback_context.agent_name)
    print("User:", callback_context.user_id)
    print("Invocation:",callback_context.invocation_id)
    return None

# 2. After agent callback
def log_after_agent(callback_context: CallbackContext):
    """
    Executes after the agent completes processing.
    """

    print("\n========== AFTER AGENT ==========")

    print("Agent:", callback_context.agent_name)

    print("Invocation:", callback_context.invocation_id)

    return None

# 3. Before toolcallback
def validate_before_tool(
        tool:BaseTool,
        args: dict[str,Any],
        tool_context:ToolContext
):
    """
    Validates tool arguments before execution.
    Block project budget calculations when
    hourly_rate exceeds the configured limit
    """
    print("\n==============Before tool===========")
    print("Agent:", tool_context.agent_name)
    print("Tool:",tool.name)
    print("Arguments:",args)

    if tool.name == "calculate_project_budget":
        hourly_rate = args.get("hourly_rate")

        if hourly_rate is None:
            return {
                "status":"Blocked",
                "message":"Hourly rate is required"
            }
        
        try:
            hourly_rate = float(hourly_rate)
        except(TypeError, ValueError):
            return {
                "status":"blocked",
                "message":"Hourly rate must be numeric"
            }

        if hourly_rate < 0 or hourly_rate > MAX_HOURLY_RATE:

            print("[SECURITY] Budget calculation blocked!")

            return {
                "status": "blocked",
                "message": (
                    f"Hourly rate must be between 0 "
                    f"and {MAX_HOURLY_RATE}."
                )
            }

    print("[SECURITY] Validation successful.")

    return None


# 4. After tool callback
def log_after_tool(
        tool: BaseTool,
        args: dict[str, Any],
        tool_context : ToolContext,
        tool_response: Any
):
    """
    Executes after a tool successfully completes.
    """

    print("\n========== AFTER TOOL ==========")

    print("Agent:", tool_context.agent_name)

    print("Tool:", tool.name)

    print("Arguments:", args)

    print("Tool Response:", tool_response)

    #Record the last successfully completed tool
    tool_context.state["last_executed_tool"] = tool.name

    return None


    