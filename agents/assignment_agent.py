
from utils.config import generate_response

def assign_tasks(task_plan):
    prompt = f"""
    You are the Assignment Agent of AutoPilot AI.

    Your responsibility is to recommend suitable teams
    for college event tasks.

    Here is the task plan:

    {task_plan}

    For each task, provide:

    1. Task ID
    2. Task Name
    3. Recommended Team
    4. Reason for the assignment

    Available teams:
    - Registration Team
    - Publicity Team
    - Venue Management Team
    - Certificate Team
    - Technical Team
    - Event Coordination Team

    Rules:
    - Assign each task to the most suitable team.
    - Do not invent individual student names.
    - Explain why the team is suitable.
    - Do not remove any tasks.

    Return the result in a structured format.
    """

    try:
        response = generate_response(prompt)
        return response
    except Exception as error:
        return f"Assignment Agent Error: {error}"


if __name__ == "__main__":
    sample_tasks = """
    Task 1: Book the event venue.
    Task 2: Open student registration.
    Task 3: Design event posters.
    Task 4: Prepare certificates.
    Task 5: Arrange the technical team.
    """

    print("\n===== AUTOPILOT AI =====")
    print("\nASSIGNMENT AGENT")
    print("\nAssigning tasks to suitable teams...\n")

    result = assign_tasks(sample_tasks)
    print(result)
