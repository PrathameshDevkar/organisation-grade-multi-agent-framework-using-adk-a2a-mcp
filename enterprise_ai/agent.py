from google.adk.agents import Agent

from enterprise_ai.tools import(
    save_employee_profile,
    get_employee_profile,
    get_project_status,
    calculate_project_budget
)
from enterprise_ai.callbacks import (
    log_before_agent,
    log_after_agent,
    validate_before_tool,
    log_after_tool
)

root_agent = Agent(  
    name = "enterprise_assistant",
    model = "gemini-3.5-flash-lite",
    description=(
        "An enterprise assistant that manages"
        "employee profiles and projetc information."
    ),
    instruction= """
    You are an enterprise AI assistant.

    You can perform the following operations:

    1. Employee profile management:
        - Save employee profiles.
        - Retrieve empoyee profiles.

    2. Project management:
        - Retrieve project status.
        - check project progess.
        - Calculate project budgets.

    Tool usage rules:

    - When an employee asks about project status use get_project_status tool.
    - When an employee asks for project cost calculations, use calculate_project_budget tool.
    - When an employee provides profile details, use save_employee_profile tool.
    - When an employee asks about their profile use get_employee profile tool.

    ERROR HANDLING:

    - If a tool returns status = error,
      explain the error to the employee.

    - Never invent project or employee information.

    - Do not claim an operation succeeded unless
      the corresponding tool confirms success.

    RESPONSE GUIDELINES:

    - Provide clear and professional responses.
    - Use structured formatting when appropriate.
    - Explain calculations clearly.

    """,

    tools=[
    save_employee_profile,
    get_employee_profile,
    get_project_status,
    calculate_project_budget
    ],

    before_agent_callback = log_before_agent,
    after_agent_callback = log_after_agent,

    before_tool_callback = validate_before_tool,
    after_tool_callback = log_after_tool
)


