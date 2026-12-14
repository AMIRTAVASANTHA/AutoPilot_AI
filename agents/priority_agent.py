
from utils.config import generate_response

def prioritize_tasks(task_plan):
    prompt = f"""
    You are the Priority Agent of AutoPilot AI.

    Your responsibility is to assign priorities
    to college event tasks.

    Here is the task plan:

    {task_plan}

    Analyse each task and assign:

    1. Task ID
    2. Task Name
    3. Priority: High, Medium, or Low
    4. Reason for the priority

    Rules:
    - High: Urgent or important tasks.
    - Medium: Important but not immediately urgent.
    - Low: Tasks that can be completed later.
    - Consider task dependencies.
    - Do not remove any tasks.
    Return the result in a structured format.
    """
    try:
        response = generate_response(prompt)
        return response
    except Exception as error:
        return f"Priority Agent Error: {error}"
if __name__ == "__main__":
    sample_tasks = """
    Task 1: Book the event venue.
    Task 2: Open student registration.
    Task 3: Design event posters.
    Task 4: Prepare certificates.
    Task 5: Arrange the technical team.
    """
    print("\n===== AUTOPILOT AI =====")
    print("\nPRIORITY AGENT")
    print("\nAnalysing task priorities...\n")
    result = prioritize_tasks(sample_tasks)
    print(result)
