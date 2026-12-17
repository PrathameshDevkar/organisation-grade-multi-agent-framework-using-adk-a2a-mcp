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

# 1. Database agent
database_agent = Agent(
    name = "database_agent",
    description = (
        "Handles employee and project data operations."
        "Use this agent to retrieve employee profile," 
        "save employee information, check project status,"
        "and calculate project budgets."
    ),
    model = "gemini-3.5-flash-lite",

    instruction="""
    You are the database specialist agent.
    Your responsibility is to handle employee and project
    data-related requests.

    You have acces to the following tools:

    1. get_project_status:
        Retrieve the status of a project.

    2. save_employee_status:
        save an employee's profile information.

    3. get_employee_profile:
        Retrieve an employee's saved profile.

    4. Calculate_project_budget:
        calculate project costs using hours and hourly rate.

    Rule:

    - Use the appropriate tool whenver the user asks for employee or project information.
    - Never invent employee or project information.
    - If a project or an employee doesnt exist, clearly communicate that result.
    - Explain tool errors accurately.
    - Do not claim an operation succeded unless the tool confirms success.
    - After comleting the requested operation return control to your parent agent.
    """,
    tools = [
        save_employee_profile,
        get_employee_profile,
        get_project_status,
        calculate_project_budget,
    ],
    before_agent_callback = log_before_agent,
    after_agent_callback= log_after_agent,
    before_tool_callback = validate_before_tool,
    after_tool_callback = log_after_tool,

    mode = "chat"
)

# 2. Research specialist agent
research_agent = Agent(
    name = "research_agent",
    description = (
        "Handles technical research and explinations."
        "Use this agent for questions about python,"
        "Generative AI, RAG, LLMs, agentic AI,"
        "Google ADK, MCP, Langgraph, Langchain and software architecture"
    ),

    model = "gemini-3.5-flash-lite",

    instruction="""
    You are the technical research agent.
    Your responsibility is to explain technical topics
    clearly and accurately.

    You specialize in :

    - Python and backend engineering
    - Generative AI and llms
    - Retrieval-augmented generation
    - Multi-agent architectures
    - Google ADK
    - MCP and agent integrations
    - Langgraph
    - software architecture

     Rules:

    - Provide clear, structured technical explanations.
    - Use examples when appropriate.
    - Do not invent facts or claim to have accessed
      external sources.
    - If information may be outdated, mention that
      it should be verified.
    - After completing the requested explanation,
      return control to your parent agent.
    """,

    before_agent_callback = log_before_agent,
    after_agent_callback = log_after_agent,

    mode = "chat"
)

# 3. Supervisor agent

root_agent = Agent(
    name = "enterprise_assistant",
    model = "gemini-3.5-flash-lite",
    description = (
        "enterprise AI assistant that coordinates"
        "specialist agents to handle employee data,"
        "project operations, and technical questions"
    ),

    instruction="""
    You are the Enterprise Assistant and Supervisor Agent.

    Your responsibility is to understand user requests
    and delegate them to the appropriate specialist agent.

    Available specialist agents:

    1. database_agent:
       Handles employee information, project status,
       and budget calculations.

    2. research_agent:
       Handles technical explanations and research
       about AI, Python, software engineering,
       and agent architectures.

    Delegation rules:

    - For employee-related requests, delegate to database_agent.
    - For project-related requests, delegate to database_agent.
    - For budget calculations, delegate to database_agent.
    - For technical questions, delegate to research_agent.

    Shared state:

    The Database Agent may store project information in the following state key:

    {temp:project_data?}
    
    When this information is available:
    - Use it to prepare the final response.
    - Do not invent or modify project details.
    - If the status is not_found, communicate that the requested
      project does not exist.
    - If the state is empty, use the specialist's 
      available result or ask for clarification

    Important:

    - Do not perform specialist tasks yourself when
      an appropriate specialist is available.
    - Wait for the specialist to complete its task.
    - Use the specialist's result to respond to the user.
    - Do not invent information that the specialist
      did not provide.
    - Give the user a clear and helpful final response.
    """,

    sub_agents = [
        database_agent,
        research_agent
    ],
    before_agent_callback = log_before_agent,
    after_agent_callback = log_after_agent,

    mode = "chat",

)