from google.adk.tools import ToolContext

def save_employee_profile(
    employee_name: str,
    department: str,
    designation:str,
    tool_context: ToolContext
) -> dict:
    """
    Save an employee's profile information
    """
    #Store profile information in user scoped state
    tool_context.state["user:employee_name"] = employee_name
    tool_context.state["user:department"] = department
    tool_context.state["user:designation"] = designation

    return{ 
        "status":"success",
        "message": "Employee information stored",
        "employee_name": employee_name,
        "designation":designation,
        "department": department
    }

def get_employee_profile(
    tool_context: ToolContext
) -> dict:
    """
    Retrieve the current employee's saved profile.
    """

    employee_name = tool_context.state.get(
        "user:employee_name"
    )

    department = tool_context.state.get(
        "user:department"
    )

    designation = tool_context.state.get( 
        "user:designation"
    )

    if not employee_name:
        return {
            "status": "not_found",
            "message": "Employee profile does not exist."
        }

    return {
        "status": "success",
        "employee_name": employee_name,
        "department": department,
        "designation": designation
    }

#Temporary database, later will replace with the postgresql
PROJECTS={
    "project alpha":{
        "project_name": "project_alpha",
        "status": "In Progress",
        "team": "Engineering",
        "completion": 75
    },

    "project beta":{
        "project_name": " Project Beta",
        "status":"Completed",
        "team": "Data Science",
        "Completion":100
    },

    "project gamma":{
        "project_name": "Project Gamma",
        "status": "Not Started",
        "team" : "Engineering",
        "completion" : 0
    }
     
}

def get_project_status(
        project_name: str,
        tool_context: ToolContext
)-> dict:
    """
    Retrieve the status and progress of an enterprise project.
    """
    project_key = project_name.strip().lower()

    project = PROJECTS.get(project_key)

    if not project:
        result =  {
            "status": "error",
            "message": f"Project {project_name} was not found."
        }

        tool_context.state["temp:project_data"] = result
        return result

    print(
        f"[TOOL EXECUTION]"
        f"Agent={tool_context.agent_name}"
        f"Invocation={tool_context.invocation_id}"
    )

    result =  {
        "status":"success",
        "project": project
    }
    tool_context.state["temp:project_data"] = result
    print("[STATE]project saved:",result)

    return result

def calculate_project_budget(
        hours: int,
        hourly_rate: float
) -> dict:
    """
    Calculate the estimated project cost
    """
    if hours <= 0:
        return {
            "status": "error",
            "message": "Working hours must be greater than zero."
        }

    if hourly_rate < 0:
        return {
            "status": "error",
            "message": "Hourly rate cannot be negative."
        }

    total_cost = hours * hourly_rate

    return {
        "status": "success",
        "hours": hours,
        "hourly_rate": hourly_rate,
        "total_cost": total_cost
    } 
