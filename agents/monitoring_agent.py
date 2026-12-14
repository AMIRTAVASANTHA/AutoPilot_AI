
from utils.config import generate_response

def monitor_tasks(task_plan, assignments):
    prompt = f"""
    You are the Execution and Monitoring Agent of AutoPilot AI.

    Your responsibility is to monitor college event tasks.

    TASK PLAN:
    {task_plan}

    TEAM ASSIGNMENTS:
    {assignments}

    Generate a monitoring report containing:

    1. Total number of tasks
    2. Task status (Not Started, In Progress, Completed)
    3. Pending tasks
    4. Possible delays or risks
    5. Recommended next actions
    6. Overall progress summary

    Rules:
    - Initially, mark all tasks as Not Started.
    - Do not claim that any task has actually been completed.
    - Do not invent deadlines or progress information.
    - Clearly identify missing information.

    Return the report in a structured format.
    """

    try:
        response = generate_response(prompt)
        return response
    except Exception as error:
        return f"Monitoring Agent Error: {error}"


if __name__ == "__main__":
    sample_plan = """
    Task 1: Book the event venue.
    Task 2: Open student registration.
    Task 3: Design event posters.
    Task 4: Prepare certificates.
    """

    sample_assignments = """
    Task 1: Venue Management Team
    Task 2: Registration Team
    Task 3: Publicity Team
    Task 4: Certificate Team
    """

    print("\n===== AUTOPILOT AI =====")
    print("\nEXECUTION AND MONITORING AGENT")
    print("\nGenerating monitoring report...\n")

    result = monitor_tasks(sample_plan, sample_assignments)
    print(result)
